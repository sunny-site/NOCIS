-- NOCIS Database Schema
-- Table 01: Research Sources

CREATE TABLE research_sources (
    source_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title VARCHAR(500) NOT NULL,
    authors TEXT,
    publication_year INTEGER,
    source_type VARCHAR(50),
    source_url TEXT NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- Table 02: Neuron Profiles

CREATE TABLE neuron_profiles (
    neuron_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    profile_name VARCHAR(100) NOT NULL UNIQUE,
    channel_type VARCHAR(100),
    is_functional BOOLEAN NOT NULL,
    activation_threshold DOUBLE PRECISION,
    model_parameters JSONB NOT NULL DEFAULT '{}',
    source_id INTEGER,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_neuron_source
        FOREIGN KEY (source_id)
        REFERENCES research_sources(source_id)
);


-- Table 03: Experiments

CREATE TABLE experiments (
    experiment_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    neuron_id INTEGER NOT NULL,
    experiment_name VARCHAR(150) NOT NULL,
    scenario_type VARCHAR(50) NOT NULL,
    duration_seconds INTEGER NOT NULL CHECK (duration_seconds > 0),
    sensor_noise DOUBLE PRECISION NOT NULL DEFAULT 0
        CHECK (sensor_noise >= 0),
    sensor_delay DOUBLE PRECISION NOT NULL DEFAULT 0
        CHECK (sensor_delay >= 0),
    random_seed INTEGER NOT NULL DEFAULT 42,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_experiment_neuron
        FOREIGN KEY (neuron_id)
        REFERENCES neuron_profiles(neuron_id)
);


-- Table 04: Sensor Readings

CREATE TABLE sensor_readings (
    reading_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    experiment_id INTEGER NOT NULL,
    elapsed_seconds DOUBLE PRECISION NOT NULL
        CHECK (elapsed_seconds >= 0),
    actual_temperature DOUBLE PRECISION NOT NULL,
    measured_temperature DOUBLE PRECISION,
    exposure_duration DOUBLE PRECISION NOT NULL DEFAULT 0
        CHECK (exposure_duration >= 0),
    temperature_rate DOUBLE PRECISION,
    alert_required BOOLEAN NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_reading_experiment
        FOREIGN KEY (experiment_id)
        REFERENCES experiments(experiment_id),

    CONSTRAINT uq_experiment_reading
        UNIQUE (experiment_id, elapsed_seconds)
);


-- Table 05: Neural Responses

CREATE TABLE neural_responses (
    response_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    reading_id BIGINT NOT NULL UNIQUE,
    stimulus_intensity DOUBLE PRECISION NOT NULL
        CHECK (stimulus_intensity >= 0),
    channel_activation DOUBLE PRECISION NOT NULL
        CHECK (channel_activation BETWEEN 0 AND 1),
    membrane_potential DOUBLE PRECISION,
    action_potential BOOLEAN NOT NULL,
    response_delay DOUBLE PRECISION
        CHECK (response_delay >= 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_response_reading
        FOREIGN KEY (reading_id)
        REFERENCES sensor_readings(reading_id)
);


-- Table 06: Model Runs

CREATE TABLE model_runs (
    model_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    model_name VARCHAR(100) NOT NULL,
    algorithm VARCHAR(100) NOT NULL,
    model_version VARCHAR(30) NOT NULL,
    hyperparameters JSONB NOT NULL DEFAULT '{}',
    training_size INTEGER CHECK (training_size > 0),
    testing_size INTEGER CHECK (testing_size > 0),
    accuracy DOUBLE PRECISION CHECK (accuracy BETWEEN 0 AND 1),
    precision_score DOUBLE PRECISION
        CHECK (precision_score BETWEEN 0 AND 1),
    recall DOUBLE PRECISION CHECK (recall BETWEEN 0 AND 1),
    f1_score DOUBLE PRECISION CHECK (f1_score BETWEEN 0 AND 1),
    training_time_seconds DOUBLE PRECISION
        CHECK (training_time_seconds >= 0),
    random_seed INTEGER NOT NULL DEFAULT 42,
    evaluation_details JSONB NOT NULL DEFAULT '{}',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- Table 07: Risk Predictions

CREATE TABLE risk_predictions (
    prediction_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    model_id INTEGER NOT NULL,
    reading_id BIGINT NOT NULL,
    predicted_alert BOOLEAN NOT NULL,
    risk_probability DOUBLE PRECISION
        CHECK (risk_probability BETWEEN 0 AND 1),
    inference_time_ms DOUBLE PRECISION
        CHECK (inference_time_ms >= 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_prediction_model
        FOREIGN KEY (model_id)
        REFERENCES model_runs(model_id),

    CONSTRAINT fk_prediction_reading
        FOREIGN KEY (reading_id)
        REFERENCES sensor_readings(reading_id),

    CONSTRAINT uq_model_prediction
        UNIQUE (model_id, reading_id)
);


-- NOCIS Database Indexes

CREATE INDEX IF NOT EXISTS idx_neuron_source
    ON neuron_profiles(source_id);

CREATE INDEX IF NOT EXISTS idx_experiment_neuron
    ON experiments(neuron_id);

CREATE INDEX IF NOT EXISTS idx_experiment_scenario
    ON experiments(scenario_type);

CREATE INDEX IF NOT EXISTS idx_sensor_temperature
    ON sensor_readings(measured_temperature);

CREATE INDEX IF NOT EXISTS idx_prediction_reading
    ON risk_predictions(reading_id);

CREATE INDEX IF NOT EXISTS idx_model_algorithm
    ON model_runs(algorithm);