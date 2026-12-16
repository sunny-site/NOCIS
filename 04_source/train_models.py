
# NOCIS - Machine Learning Engine

import time
import numpy as np
import pandas as pd
import joblib

from pathlib import Path
from database import get_connection
from psycopg.types.json import Jsonb

from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier
)

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "02_data" / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

RANDOM_SEED = 42

FEATURES = [
    "measured_temperature",
    "temperature_rate",
    "rolling_mean",
    "rolling_max",
    "measured_exposure",
    "missing_sensor"
]


def load_data():

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("""
                SELECT
                    s.reading_id,
                    s.experiment_id,
                    s.elapsed_seconds,
                    s.measured_temperature,
                    s.temperature_rate,
                    s.alert_required,
                    e.random_seed
                FROM sensor_readings s
                JOIN experiments e
                    ON s.experiment_id = e.experiment_id
                ORDER BY
                    s.experiment_id,
                    s.elapsed_seconds;
            """)

            columns = [
                column.name
                for column in cursor.description
            ]

            return pd.DataFrame(
                cursor.fetchall(),
                columns=columns
            )


def prepare_features(data):

    data = data.copy()

    data["measured_temperature"] = pd.to_numeric(
        data["measured_temperature"],
        errors="coerce"
    )

    data["temperature_rate"] = pd.to_numeric(
        data["temperature_rate"],
        errors="coerce"
    )

    data["missing_sensor"] = (
        data["measured_temperature"]
        .isna()
        .astype(int)
    )

    groups = data.groupby("experiment_id")

    data["rolling_mean"] = groups[
        "measured_temperature"
    ].transform(
        lambda x: x.rolling(
            5, min_periods=1
        ).mean()
    )

    data["rolling_max"] = groups[
        "measured_temperature"
    ].transform(
        lambda x: x.rolling(
            5, min_periods=1
        ).max()
    )

    def exposure_counter(series):

        count = 0
        values = []

        for value in series:

            if pd.notna(value) and value >= 40:
                count += 1
            else:
                count = 0

            values.append(count)

        return pd.Series(
            values,
            index=series.index
        )

    data["measured_exposure"] = groups[
        "measured_temperature"
    ].transform(exposure_counter)

    return data


def evaluate(y_true, y_pred):

    tn, fp, fn, tp = confusion_matrix(
        y_true,
        y_pred,
        labels=[0, 1]
    ).ravel()

    return {
        "accuracy": float(
            accuracy_score(y_true, y_pred)
        ),
        "precision": float(
            precision_score(
                y_true, y_pred,
                zero_division=0
            )
        ),
        "recall": float(
            recall_score(
                y_true, y_pred,
                zero_division=0
            )
        ),
        "f1": float(
            f1_score(
                y_true, y_pred,
                zero_division=0
            )
        ),
        "true_negative": int(tn),
        "false_positive": int(fp),
        "false_negative": int(fn),
        "true_positive": int(tp)
    }


def save_results(
    name,
    algorithm,
    parameters,
    metrics,
    training_size,
    testing_size,
    training_time,
    reading_ids,
    predictions,
    probabilities,
    inference_time,
    split_details
):

    details = {
        **metrics,
        **split_details
    }

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("""
                INSERT INTO model_runs (
                    model_name,
                    algorithm,
                    model_version,
                    hyperparameters,
                    training_size,
                    testing_size,
                    accuracy,
                    precision_score,
                    recall,
                    f1_score,
                    training_time_seconds,
                    random_seed,
                    evaluation_details
                )
                VALUES (
                    %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s, %s, %s
                )
                RETURNING model_id;
            """, (
                name,
                algorithm,
                "1.0",
                Jsonb(parameters),
                training_size,
                testing_size,
                metrics["accuracy"],
                metrics["precision"],
                metrics["recall"],
                metrics["f1"],
                training_time,
                RANDOM_SEED,
                Jsonb(details)
            ))

            model_id = cursor.fetchone()[0]

            records = [
                (
                    model_id,
                    int(reading_id),
                    bool(prediction),
                    None if probability is None
                    else float(probability),
                    float(inference_time)
                )
                for reading_id, prediction, probability
                in zip(
                    reading_ids,
                    predictions,
                    probabilities
                )
            ]

            cursor.executemany("""
                INSERT INTO risk_predictions (
                    model_id,
                    reading_id,
                    predicted_alert,
                    risk_probability,
                    inference_time_ms
                )
                VALUES (%s, %s, %s, %s, %s);
            """, records)

    return model_id


def print_metrics(name, metrics):

    print("\n" + "-" * 50)
    print("Model:", name)
    print("-" * 50)

    print(f"Accuracy : {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall   : {metrics['recall']:.4f}")
    print(f"F1-score : {metrics['f1']:.4f}")

    print(
        "False negatives:",
        metrics["false_negative"]
    )

    print(
        "False positives:",
        metrics["false_positive"]
    )


def train_models():

    print("=" * 50)
    print("NOCIS - Machine Learning Engine")
    print("=" * 50)

    data = prepare_features(load_data())

    if data.empty:
        raise ValueError("No sensor data found.")

    X = data[FEATURES]
    y = data["alert_required"].astype(int)

    # Group-based split prevents duplicated
    # simulation scenarios entering both datasets.

    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.20,
        random_state=RANDOM_SEED
    )

    train_index, test_index = next(
        splitter.split(
            X,
            y,
            groups=data["random_seed"]
        )
    )

    X_train = X.iloc[train_index]
    X_test = X.iloc[test_index]

    y_train = y.iloc[train_index]
    y_test = y.iloc[test_index]

    reading_ids = data.iloc[
        test_index
    ]["reading_id"].tolist()

    train_groups = set(
        data.iloc[train_index]["random_seed"]
    )

    test_groups = set(
        data.iloc[test_index]["random_seed"]
    )

    assert train_groups.isdisjoint(test_groups)

    split_details = {
        "split_method": "GroupShuffleSplit",
        "training_groups": len(train_groups),
        "testing_groups": len(test_groups),
        "group_overlap": 0,
        "features": FEATURES
    }

    print("Total dataset:", len(data))
    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))
    print("Group overlap: 0")

    models = {

        "Logistic Regression": LogisticRegression(
            max_iter=1000,
            random_state=RANDOM_SEED
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            max_depth=12,
            random_state=RANDOM_SEED,
            n_jobs=-1
        ),

        "Gradient Boosting": GradientBoostingClassifier(
            n_estimators=100,
            random_state=RANDOM_SEED
        )
    }

    results = []

    for name, classifier in models.items():

        pipeline = Pipeline([
            (
                "imputer",
                SimpleImputer(strategy="median")
            ),
            (
                "scaler",
                StandardScaler()
            ),
            (
                "classifier",
                classifier
            )
        ])

        start = time.perf_counter()

        pipeline.fit(X_train, y_train)

        training_time = (
            time.perf_counter() - start
        )

        start = time.perf_counter()

        predictions = pipeline.predict(X_test)

        probabilities = pipeline.predict_proba(
            X_test
        )[:, 1]

        inference_time = (
            (time.perf_counter() - start)
            * 1000 / len(X_test)
        )

        metrics = evaluate(
            y_test,
            predictions
        )

        model_id = save_results(
            name,
            classifier.__class__.__name__,
            classifier.get_params(),
            metrics,
            len(X_train),
            len(X_test),
            training_time,
            reading_ids,
            predictions,
            probabilities,
            inference_time,
            split_details
        )

        filename = (
            name.lower().replace(" ", "_")
            + f"_{model_id}.joblib"
        )

        joblib.dump(
            pipeline,
            MODEL_DIR / filename
        )

        print_metrics(name, metrics)

        results.append({
            "model": name,
            **metrics
        })

    # Traditional rule-based baseline

    start = time.perf_counter()

    measured = X_test["measured_temperature"]

    baseline = (
        (measured >= 48) |
        (
            (measured >= 40) &
            (X_test["measured_exposure"] >= 15)
        )
    ).astype(int)

    inference_time = (
        (time.perf_counter() - start)
        * 1000 / len(X_test)
    )

    metrics = evaluate(
        y_test,
        baseline
    )

    save_results(
        "Rule-Based System",
        "Threshold Rules",
        {
            "high_threshold": 48,
            "exposure_threshold": 40,
            "duration_threshold": 15
        },
        metrics,
        None,
        len(X_test),
        0.0,
        reading_ids,
        baseline,
        [None] * len(X_test),
        inference_time,
        split_details
    )

    print_metrics(
        "Rule-Based System",
        metrics
    )

    results.append({
        "model": "Rule-Based System",
        **metrics
    })

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        BASE_DIR / "02_data" / "model_results.csv",
        index=False
    )

    print("\n" + "=" * 50)
    print("NOCIS - Model Comparison")
    print("=" * 50)

    print(
        results_df[
            [
                "model",
                "accuracy",
                "precision",
                "recall",
                "f1"
            ]
        ].to_string(index=False)
    )

    print("\nAll predictions saved to PostgreSQL.")
    print("Model training completed successfully.")


if __name__ == "__main__":
    train_models()
