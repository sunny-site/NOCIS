
# =========================================================
# NOCIS - Nociceptive Computational Intelligence System
# Developed by Pelin Surun
# Biruni University - Software Engineering
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from html import escape
from database import get_connection
from simulation import simulate_neural_response


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="NOCIS | Sensory Intelligence",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

PURPLE = "#B69AF5"
LAVENDER = "#DAC8FF"
BLUE = "#83A8ED"
GREEN = "#78D6BE"
RED = "#F48D9F"
GOLD = "#E8C58D"

PALETTE = [
    PURPLE,
    BLUE,
    GREEN,
    GOLD
]


# =========================================================
# VISUAL IDENTITY
# =========================================================

st.markdown("""
<style>

.stApp {
    background: radial-gradient(
        ellipse at top right,
        #21162F 0%,
        #0A0C17 45%,
        #090B14 100%
    );
    color: #E9E3F5;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #151020,
        #0F1220
    );
    border-right: 1px solid #30263F;
}

.block-container {
    max-width: 1500px;
    padding: 3.5rem 2rem 2rem;
}

h1, h2, h3 {
    color: #E2D5FA !important;
    letter-spacing: -0.5px;
}

[data-testid="stSidebar"]
[role="radiogroup"] label {
    background: #191526;
    border: 1px solid #332943;
    border-radius: 11px;
    padding: 12px;
    margin-bottom: 7px;
    transition: 0.25s ease;
}

[data-testid="stSidebar"]
[role="radiogroup"] label:hover {
    background: #302443;
    border-color: #B69AF5;
}

[data-testid="stSidebar"]
label:has(input:checked) {
    background: #352647 !important;
    border-color: #9A7BC9 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #1B152A,
        #121626
    );
    border: 1px solid #40334F;
    border-radius: 16px;
    padding: 16px;
}

[data-testid="stMetricValue"] {
    color: #DCC9FF;
    font-size: clamp(18px, 2vw, 30px);
}

[data-testid="stMetricValue"] > div {
    white-space: normal !important;
    overflow-wrap: anywhere;
}

[data-testid="stMetricLabel"] p {
    white-space: normal !important;
}

.brand-logo {
    font-size: 32px;
    font-weight: 700;
    letter-spacing: 8px;
    color: #E2CFFF;
}

.brand-subtitle {
    font-size: 10px;
    letter-spacing: 2px;
    color: #9484AD;
    margin-bottom: 20px;
}

.hero {
    position: relative;
    overflow: hidden;
    border: 1px solid #57416F;
    border-radius: 24px;
    background: linear-gradient(
        115deg,
        #261834,
        #141629 75%
    );
    padding: 38px;
    margin-bottom: 22px;
    box-shadow: 0 15px 45px #00000025;
}

.hero-content {
    position: relative;
    z-index: 2;
    max-width: 72%;
}

.eyebrow {
    color: #BB9FE9;
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.hero-title {
    font-size: clamp(38px, 6vw, 76px);
    font-weight: 800;
    letter-spacing: 10px;
    line-height: 1.2;
    color: #EADFFF;
    text-shadow: 0 0 30px #B69AF533;
}

.tagline {
    color: #C5AFE9;
    font-size: 19px;
    font-style: italic;
    margin: 12px 0;
}

.hero-description {
    font-size: 14px;
    line-height: 1.8;
    color: #B7ACC8;
}

.version-label {
    display: inline-block;
    margin-top: 18px;
    padding: 7px 12px;
    border: 1px solid #645078;
    border-radius: 30px;
    color: #CBB4F3;
    font-size: 10px;
    letter-spacing: 2px;
}

.neural-art {
    position: absolute;
    width: 43%;
    height: 100%;
    right: -10px;
    top: 0;
    pointer-events: none;
    opacity: 0.75;
}

.neural-pulse {
    animation: neuralPulse 4s
        ease-in-out infinite;
}

@keyframes neuralPulse {
    0%, 100% { opacity: 0.45; }
    50% { opacity: 1; }
}

.kpi-grid {
    display: grid;
    grid-template-columns:
        repeat(auto-fit, minmax(155px, 1fr));
    gap: 14px;
    margin: 20px 0 28px;
}

.kpi-card {
    background: linear-gradient(
        145deg,
        #1C162A,
        #111625
    );
    border: 1px solid #40334F;
    border-radius: 17px;
    padding: 20px;
    min-width: 0;
    transition: 0.25s ease;
}

.kpi-card:hover {
    transform: translateY(-3px);
    border-color: #B69AF5;
    box-shadow: 0 0 25px #B69AF51A;
}

.kpi-icon {
    font-size: 22px;
    color: #B69AF5;
    margin-bottom: 12px;
}

.kpi-label {
    color: #AFA0C5;
    font-size: 11px;
    letter-spacing: 1px;
    line-height: 1.6;
    overflow-wrap: anywhere;
}

.kpi-value {
    color: #E3D1FF;
    font-size: clamp(23px, 2.7vw, 36px);
    font-weight: 600;
    line-height: 1.5;
    overflow-wrap: anywhere;
}

.kpi-detail {
    color: #A094B5;
    font-size: 11px;
    line-height: 1.6;
}

.section-heading {
    color: #AB91D5;
    font-size: 11px;
    letter-spacing: 3px;
    margin-top: 20px;
    margin-bottom: 8px;
}

.insight-panel {
    border: 1px solid #453654;
    background: #191529;
    border-radius: 16px;
    padding: 22px;
    line-height: 1.8;
    margin: 15px 0;
    color: #D7CAE8;
}

.developer-card {
    border-top: 1px solid #342942;
    padding-top: 20px;
    margin-top: 25px;
}

.developer-label {
    font-size: 10px;
    letter-spacing: 2px;
    color: #A28CBF;
}

.developer-name {
    font-size: 17px;
    font-weight: 500;
    color: #DFC9FF;
    margin-top: 8px;
}

.developer-detail {
    font-size: 11px;
    line-height: 1.8;
    color: #A196B4;
}

.footer {
    border-top: 1px solid #33283F;
    margin-top: 50px;
    padding: 30px 15px;
    text-align: center;
    color: #9A8BAF;
    font-size: 12px;
    line-height: 1.9;
}

@media (max-width: 800px) {

    .block-container {
        padding: 3rem 1rem 1rem;
    }

    .hero {
        padding: 24px;
    }

    .hero-content {
        max-width: 100%;
    }

    .neural-art {
        opacity: 0.18;
        width: 65%;
    }

    .hero-title {
        letter-spacing: 5px;
    }

    .kpi-grid {
        grid-template-columns:
            repeat(auto-fit, minmax(135px, 1fr));
    }
}

@media (prefers-reduced-motion: reduce) {
    .neural-pulse {
        animation: none;
    }
    .kpi-card {
        transition: none;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# DATABASE ACCESS
# =========================================================

def query(sql, params=None):

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(sql, params)

            columns = [
                column.name
                for column in cursor.description
            ]

            return pd.DataFrame(
                cursor.fetchall(),
                columns=columns
            )


def load_profiles():

    return query("""
        SELECT *
        FROM neuron_profiles
        ORDER BY neuron_id;
    """)


def load_models():

    return query("""
        SELECT *
        FROM model_runs
        ORDER BY f1_score DESC NULLS LAST;
    """)


# =========================================================
# DESIGN HELPERS
# =========================================================

def format_number(value):

    return f"{int(value):,}".replace(",", ".")


def format_percent(value):

    return f"%{value * 100:.2f}".replace(".", ",")


def style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#121321",
        font=dict(
            color="#DED5EC",
            family="Arial",
            size=12
        ),
        height=height,
        margin=dict(
            l=30,
            r=30,
            t=55,
            b=45
        ),
        hoverlabel=dict(
            bgcolor="#251D37",
            font_color="#EADFFF"
        ),
        legend=dict(
            orientation="h",
            y=-0.22
        )
    )

    fig.update_xaxes(
        gridcolor="#272438",
        zerolinecolor="#332B44",
        automargin=True
    )

    fig.update_yaxes(
        gridcolor="#272438",
        zerolinecolor="#332B44",
        automargin=True
    )

    return fig


def show_chart(fig, height=400):

    st.plotly_chart(
        style_chart(fig, height),
        width="stretch",
        config={
            "displaylogo": False,
            "responsive": True
        }
    )


def section(label, title, description=None):

    st.markdown(
        f'<div class="section-heading">'
        f'{escape(label)}</div>',
        unsafe_allow_html=True
    )

    st.title(title)

    if description:
        st.caption(description)


def show_cards(items):

    cards = []

    for icon, label, value, detail in items:

        cards.append(
            f'<div class="kpi-card">'
            f'<div class="kpi-icon">'
            f'{escape(str(icon))}</div>'
            f'<div class="kpi-label">'
            f'{escape(str(label))}</div>'
            f'<div class="kpi-value">'
            f'{escape(str(value))}</div>'
            f'<div class="kpi-detail">'
            f'{escape(str(detail))}</div>'
            f'</div>'
        )

    html = (
        '<div class="kpi-grid">'
        + "".join(cards)
        + '</div>'
    )

    st.markdown(
        html,
        unsafe_allow_html=True
    )


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
<div style="text-align:center;padding:15px 0;">
<svg width="85" height="85"
     viewBox="0 0 100 100">
<g stroke="#B69AF5" fill="none"
   stroke-width="1.2">
<circle cx="50" cy="50" r="15"/>
<circle cx="50" cy="50" r="23"
        stroke-dasharray="3 5"/>
<path d="M50 35 L50 5
         M61 39 L85 15
         M65 50 L95 50
         M61 61 L85 85
         M50 65 L50 95
         M39 61 L15 85
         M35 50 L5 50
         M39 39 L15 15"/>
<path d="M36 50 H44 L49 38
         L54 63 L59 50 H65"
      stroke="#E6D6FF"
      stroke-width="2.5"/>
</g>
<g fill="#CBB4F5">
<circle cx="50" cy="5" r="3"/>
<circle cx="85" cy="15" r="3"/>
<circle cx="95" cy="50" r="3"/>
<circle cx="85" cy="85" r="3"/>
<circle cx="50" cy="95" r="3"/>
<circle cx="15" cy="85" r="3"/>
<circle cx="5" cy="50" r="3"/>
<circle cx="15" cy="15" r="3"/>
</g>
</svg>
<div class="brand-logo">NOCIS</div>
<div class="brand-subtitle">
SENSORY INTELLIGENCE
</div>
</div>
""", unsafe_allow_html=True)

    st.divider()

    navigation = {
        "Overview": "◈  Overview",
        "Neural Laboratory": "✳  Neural Laboratory",
        "Experiment Explorer": "⌁  Experiment Explorer",
        "ML Analytics": "▥  ML Analytics",
        "Scientific Foundation": "◇  Scientific Foundation"
    }

    page = st.radio(
        "RESEARCH WORKSPACE",
        list(navigation.keys()),
        format_func=lambda item: navigation[item]
    )

    st.divider()

    st.markdown("### System Status")

    try:

        status = query("""
            SELECT current_database() AS database;
        """)

        st.success("● PostgreSQL Online")

        st.caption(
            f"Database: "
            f"{status.iloc[0]['database']}"
        )

    except Exception:

        st.error("Database connection failed.")
        st.stop()

    st.caption("Research Environment / v2.0")
    st.caption("Computational Neuroscience")

    st.markdown("""
<div class="developer-card">
<div class="developer-label">
DESIGNED & DEVELOPED BY
</div>
<div class="developer-name">
Pelin Surun
</div>
<div class="developer-detail">
Software Engineering<br>
Biruni University<br>
DBMS Research Project · 2026
</div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 01 - OVERVIEW
# =========================================================

if page == "Overview":

    st.markdown("""
<div class="hero">
<svg class="neural-art"
     viewBox="0 0 300 260">
<defs>
<radialGradient id="glow">
<stop offset="0%" stop-color="#B69AF5"
      stop-opacity=".35"/>
<stop offset="100%" stop-color="#B69AF5"
      stop-opacity="0"/>
</radialGradient>
</defs>
<circle cx="170" cy="130" r="125"
        fill="url(#glow)"/>
<g class="neural-pulse"
   stroke="#B69AF5"
   fill="none"
   stroke-width="1.2">
<circle cx="170" cy="130" r="26"/>
<circle cx="170" cy="130" r="40"
        stroke-dasharray="3 7"/>
<circle cx="170" cy="130" r="62"
        stroke-opacity=".2"/>
<path d="M170 104 Q130 55 65 20"/>
<path d="M150 113 Q90 65 15 85"/>
<path d="M144 130 Q65 135 15 175"/>
<path d="M150 150 Q100 200 60 245"/>
<path d="M170 156 Q175 215 175 255"/>
<path d="M190 150 Q245 185 290 220"/>
<path d="M196 130 Q250 130 300 100"/>
<path d="M190 110 Q240 55 280 20"/>
<path d="M170 104 Q190 50 175 5"/>
<path d="M65 20 L100 8 M65 20 L30 35
         M15 85 L55 110
         M60 245 L105 230
         M280 20 L295 55"/>
<g fill="#DCC8FF">
<circle cx="65" cy="20" r="4"/>
<circle cx="15" cy="85" r="3"/>
<circle cx="15" cy="175" r="4"/>
<circle cx="60" cy="245" r="3"/>
<circle cx="175" cy="255" r="4"/>
<circle cx="290" cy="220" r="3"/>
<circle cx="300" cy="100" r="4"/>
<circle cx="280" cy="20" r="3"/>
<circle cx="175" cy="5" r="4"/>
</g>
<path d="M147 130 H158 L167 110
         L176 151 L184 130 H194"
      stroke="#F0E4FF"
      stroke-width="3"/>
</g>
</svg>
<div class="hero-content">
<div class="eyebrow">
COMPUTATIONAL NEUROSCIENCE / 2026
</div>
<div class="hero-title">NOCIS</div>
<div class="tagline">
Beyond biological perception.
</div>
<div class="hero-description">
Nociceptive Computational Intelligence System
<br><br>
CIPA araştırmalarından ilham alan hesaplamalı
duyusal risk analizi, makine öğrenmesi ve
nöronal simülasyon platformu.
</div>
<div class="version-label">
RESEARCH PROTOTYPE / V2.0
</div>
</div>
</div>
""", unsafe_allow_html=True)

    stats = query("""
        SELECT
            (SELECT COUNT(*) FROM experiments)
                AS experiments,
            (SELECT COUNT(*) FROM sensor_readings)
                AS readings,
            (SELECT COUNT(*) FROM neural_responses)
                AS responses,
            (SELECT COUNT(*) FROM risk_predictions)
                AS predictions;
    """).iloc[0]

    st.markdown("""
<div class="section-heading">
01 / RESEARCH DATA
</div>
""", unsafe_allow_html=True)

    show_cards([
        (
            "◇",
            "DENEY SAYISI",
            format_number(stats["experiments"]),
            "Experimental scenarios"
        ),
        (
            "⌁",
            "SENSÖR ÖLÇÜMÜ",
            format_number(stats["readings"]),
            "Synthetic telemetry"
        ),
        (
            "✳",
            "NÖRONAL TEPKİ",
            format_number(stats["responses"]),
            "Neural simulation"
        ),
        (
            "◈",
            "MODEL TAHMİNİ",
            format_number(stats["predictions"]),
            "Classification outputs"
        )
    ])

    st.divider()

    models = load_models()

    if not models.empty:

        best = models.iloc[0]

        st.markdown("""
<div class="section-heading">
02 / RESEARCH INSIGHTS
</div>
""", unsafe_allow_html=True)

        st.subheader("Araştırma Sonuçları")

        show_cards([
            (
                "✦",
                "EN YÜKSEK F1 MODELİ",
                best["model_name"],
                "Best performing method"
            ),
            (
                "◎",
                "ACCURACY",
                format_percent(best["accuracy"]),
                "Classification accuracy"
            ),
            (
                "⌁",
                "RECALL",
                format_percent(best["recall"]),
                "Alert detection rate"
            )
        ])

        fig = px.bar(
            models,
            x="model_name",
            y="f1_score",
            color="model_name",
            color_discrete_sequence=PALETTE,
            title="Model Performans Karşılaştırması",
            labels={
                "model_name": "Algoritma",
                "f1_score": "F1-score"
            }
        )

        fig.update_traces(
            texttemplate="%{y:.2%}",
            textposition="outside",
            marker_line_width=0,
            cliponaxis=False
        )

        fig.update_layout(showlegend=False)

        fig.update_yaxes(
            range=[0, 1.12],
            tickformat=".0%"
        )

        show_chart(fig, 420)

        baseline = models[
            models["model_name"] == "Rule-Based System"
        ]

        forest = models[
            models["model_name"] == "Random Forest"
        ]

        if not baseline.empty and not forest.empty:

            baseline_fn = baseline.iloc[0][
                "evaluation_details"
            ].get("false_negative", 0)

            forest_fn = forest.iloc[0][
                "evaluation_details"
            ].get("false_negative", 0)

            if baseline_fn > 0:

                improvement = (
                    1 - forest_fn / baseline_fn
                )

                st.markdown(f"""
<div class="insight-panel">
<div class="eyebrow">KEY RESEARCH FINDING</div>
<h3 style="margin:0;color:#E0CAFF;">
{format_percent(improvement)} daha az kaçırılan uyarı
</h3>
<p>Random Forest modeli, tanımlanan sentetik test
koşullarında geleneksel eşik tabanlı yönteme
kıyasla {baseline_fn - forest_fn} daha az
uyarıyı kaçırmıştır.</p>
<p style="font-size:12px;color:#AFA0C5;">
Bu kazanım yanlış alarm sayısındaki artışla
birlikte değerlendirilmelidir.
</p>
</div>
""", unsafe_allow_html=True)

    st.info(
        "NOCIS eğitim ve araştırma amaçlı bir "
        "simülasyon prototipidir. Klinik teşhis, "
        "tedavi veya gerçek hasta risk tahmini yapmaz."
    )


# =========================================================
# 02 - NEURAL LABORATORY
# =========================================================

elif page == "Neural Laboratory":

    section(
        "MODULE 02 / COMPUTATIONAL NEUROSCIENCE",
        "Neural Laboratory",
        "İnteraktif iyon kanalı ve nöronal "
        "aktivite simülasyonu."
    )

    profiles = load_profiles()

    if profiles.empty:
        st.warning("Nöron profili bulunamadı.")
        st.stop()

    left, right = st.columns([1, 2])

    with left:

        st.subheader("Simulation Controls")

        selected = st.selectbox(
            "Nöron Profili",
            profiles["profile_name"].tolist()
        )

        temperature = st.slider(
            "Simüle Edilen Sıcaklık (°C)",
            20.0,
            60.0,
            45.0,
            0.5
        )

        light = st.slider(
            "Normalize Optik Uyaran",
            0.0,
            1.0,
            0.8,
            0.05
        )

        profile = profiles[
            profiles["profile_name"] == selected
        ].iloc[0].to_dict()

        st.caption(
            f"Kanal: {profile['channel_type']}"
        )

        response = simulate_neural_response(
            temperature,
            profile,
            light
        )

        st.metric(
            "Kanal Aktivasyonu",
            f"{response['channel_activation']:.4f}"
        )

        potential = response["membrane_potential"]

        st.metric(
            "Model Membran Potansiyeli",
            "N/A" if potential is None
            else f"{potential:.2f} mV"
        )

        if response["action_potential"]:

            st.success(
                "Model ateşleme koşulu sağlandı."
            )

        else:

            st.warning(
                "Model ateşleme koşulu sağlanmadı."
            )

    with right:

        intensities = np.linspace(0, 1, 150)

        activations = []

        for intensity in intensities:

            result = simulate_neural_response(
                temperature=20 + 40 * intensity,
                profile=profile,
                light_intensity=float(intensity)
            )

            activations.append(
                result["channel_activation"]
            )

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=intensities,
            y=activations,
            mode="lines",
            name="Kanal Aktivasyonu",
            fill="tozeroy",
            fillcolor="rgba(182,154,245,0.12)",
            line=dict(
                color=PURPLE,
                width=4
            )
        ))

        fig.add_trace(go.Scatter(
            x=[response["stimulus_intensity"]],
            y=[response["channel_activation"]],
            mode="markers",
            name="Mevcut Uyaran",
            marker=dict(
                color=GOLD,
                size=15,
                line=dict(
                    color="#F5E8FF",
                    width=2
                )
            )
        ))

        fig.update_layout(
            title="Neural Activation Curve",
            xaxis_title="Normalize Uyaran Şiddeti",
            yaxis_title="Kanal Aktivasyonu"
        )

        fig.update_yaxes(range=[-0.05, 1.05])

        show_chart(fig, 470)

    st.divider()

    st.subheader("Comparative Neural Response")

    comparison = []

    for record in profiles.to_dict("records"):

        result = simulate_neural_response(
            temperature,
            record,
            light
        )

        comparison.append({
            "Profil": record["profile_name"],
            "Aktivasyon": result["channel_activation"],
            "Ateşleme": result["action_potential"]
        })

    comparison_df = pd.DataFrame(comparison)

    fig = px.bar(
        comparison_df,
        x="Profil",
        y="Aktivasyon",
        color="Profil",
        color_discrete_sequence=[
            GREEN,
            RED,
            PURPLE
        ]
    )

    fig.update_traces(
        texttemplate="%{y:.4f}",
        textposition="outside",
        cliponaxis=False
    )

    fig.update_layout(showlegend=False)
    fig.update_yaxes(range=[0, 1.15])

    show_chart(fig, 350)

    st.dataframe(
        comparison_df,
        width="stretch",
        hide_index=True
    )

    st.warning(
        "Bu değerler basitleştirilmiş matematiksel "
        "model sonuçlarıdır. Gerçek hücre ölçümleri "
        "veya optogenetik uygulama dozları değildir."
    )


# =========================================================
# 03 - EXPERIMENT EXPLORER
# =========================================================

elif page == "Experiment Explorer":

    section(
        "MODULE 03 / EXPERIMENTAL TELEMETRY",
        "Experiment Explorer",
        "PostgreSQL üzerinden kayıtlı deneyleri "
        "ve duyusal ölçümleri incele."
    )

    experiments = query("""
        SELECT
            e.*,
            n.profile_name
        FROM experiments e
        JOIN neuron_profiles n
            ON e.neuron_id = n.neuron_id
        ORDER BY e.experiment_id;
    """)

    if experiments.empty:

        st.warning("Kayıtlı deney bulunamadı.")
        st.stop()

    c1, c2 = st.columns(2)

    with c1:

        scenario = st.selectbox(
            "Deney Senaryosu",
            experiments["scenario_type"].unique()
        )

    with c2:

        profile_name = st.selectbox(
            "Nöron Profili",
            experiments["profile_name"].unique()
        )

    only_test = st.checkbox(
        "Yalnızca kayıtlı ML tahmini olan deneyleri göster"
    )

    filtered = experiments[
        (experiments["scenario_type"] == scenario) &
        (experiments["profile_name"] == profile_name)
    ].copy()

    if only_test:

        test_experiments = query("""
            SELECT DISTINCT s.experiment_id
            FROM sensor_readings s
            JOIN risk_predictions p
                ON s.reading_id = p.reading_id;
        """)

        filtered = filtered[
            filtered["experiment_id"].isin(
                test_experiments["experiment_id"]
            )
        ]

    if filtered.empty:

        st.warning(
            "Bu filtreye uygun deney bulunamadı."
        )

        st.stop()

    options = dict(zip(
        filtered["experiment_id"],
        filtered["experiment_name"]
    ))

    experiment_id = st.selectbox(
        "Deney Seç",
        list(options.keys()),
        format_func=lambda x: options[x]
    )

    experiment = filtered[
        filtered["experiment_id"] == experiment_id
    ].iloc[0]

    readings = query("""
        SELECT
            s.*,
            n.channel_activation,
            n.action_potential,
            n.membrane_potential
        FROM sensor_readings s
        JOIN neural_responses n
            ON s.reading_id = n.reading_id
        WHERE s.experiment_id = %s
        ORDER BY s.elapsed_seconds;
    """, (int(experiment_id),))

    if readings.empty:

        st.warning("Sensör ölçümü bulunamadı.")
        st.stop()

    show_cards([
        (
            "⌁",
            "SENSÖR GÜRÜLTÜSÜ",
            experiment["sensor_noise"],
            "Simulated sensor noise"
        ),
        (
            "◷",
            "SENSÖR GECİKMESİ",
            f"{experiment['sensor_delay']} s",
            "Sensor response delay"
        ),
        (
            "◇",
            "EKSİK ÖLÇÜM",
            readings[
                "measured_temperature"
            ].isna().sum(),
            "Missing telemetry"
        ),
        (
            "!",
            "REFERANS UYARI",
            readings["alert_required"].sum(),
            "Synthetic reference labels"
        )
    ])

    tab1, tab2, tab3, tab4 = st.tabs([
        "Thermal Analysis",
        "Neural Activity",
        "Digital & Optical Response",
        "Raw Data"
    ])

    with tab1:

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=readings["elapsed_seconds"],
            y=readings["actual_temperature"],
            name="Referans Sıcaklık",
            line=dict(
                color=PURPLE,
                width=3
            )
        ))

        fig.add_trace(go.Scatter(
            x=readings["elapsed_seconds"],
            y=readings["measured_temperature"],
            name="Sensör Ölçümü",
            connectgaps=False,
            line=dict(
                color=BLUE,
                width=2
            )
        ))

        alerts = readings[
            readings["alert_required"]
        ]

        fig.add_trace(go.Scatter(
            x=alerts["elapsed_seconds"],
            y=alerts["actual_temperature"],
            mode="markers",
            name="Referans Uyarı",
            marker=dict(
                color=RED,
                size=6
            )
        ))

        fig.update_layout(
            title="Thermal Signal Analysis",
            xaxis_title="Zaman (s)",
            yaxis_title="Sıcaklık (°C)"
        )

        show_chart(fig, 480)

    with tab2:

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=readings["elapsed_seconds"],
            y=readings["channel_activation"],
            fill="tozeroy",
            fillcolor="rgba(182,154,245,0.15)",
            line=dict(
                color=PURPLE,
                width=3
            ),
            name="Kanal Aktivasyonu"
        ))

        fig.update_layout(
            title="Simulated Neural Activity",
            xaxis_title="Zaman (s)",
            yaxis_title="Aktivasyon"
        )

        fig.update_yaxes(range=[0, 1.05])

        show_chart(fig, 400)

        st.caption(
            "Grafik, seçili nöron profilinin "
            "veritabanına kaydedilen simülasyon "
            "sonuçlarını göstermektedir."
        )

    with tab3:

        predictions = query("""
            SELECT
                s.elapsed_seconds,
                s.alert_required,
                p.predicted_alert,
                p.risk_probability,
                m.model_id,
                m.model_name
            FROM risk_predictions p
            JOIN sensor_readings s
                ON p.reading_id = s.reading_id
            JOIN model_runs m
                ON p.model_id = m.model_id
            WHERE s.experiment_id = %s
            ORDER BY s.elapsed_seconds;
        """, (int(experiment_id),))

        if predictions.empty:

            st.info(
                "Bu deney için kayıtlı test tahmini "
                "bulunmuyor. Yalnızca ML tahmini olan "
                "deneyleri göster seçeneğini kullanabilirsin."
            )

        else:

            model_options = dict(zip(
                predictions["model_id"],
                predictions["model_name"]
            ))

            selected_model = st.selectbox(
                "Tahmin Yöntemi",
                list(model_options.keys()),
                format_func=lambda x: model_options[x]
            )

            selected_predictions = predictions[
                predictions["model_id"] == selected_model
            ].copy()

            fig = go.Figure()

            fig.add_trace(go.Scatter(
                x=selected_predictions[
                    "elapsed_seconds"
                ],
                y=selected_predictions[
                    "alert_required"
                ].astype(int),
                name="Referans Uyarı",
                line=dict(
                    color=RED,
                    width=3
                ),
                line_shape="hv"
            ))

            fig.add_trace(go.Scatter(
                x=selected_predictions[
                    "elapsed_seconds"
                ],
                y=selected_predictions[
                    "predicted_alert"
                ].astype(int),
                name="Model Tahmini",
                line=dict(
                    color=GREEN,
                    width=2,
                    dash="dash"
                ),
                line_shape="hv"
            ))

            fig.update_layout(
                title="Digital Alert Response",
                xaxis_title="Zaman (s)",
                yaxis_title="Uyarı Durumu"
            )

            fig.update_yaxes(
                tickvals=[0, 1],
                ticktext=[
                    "Uyarı Yok",
                    "Uyarı Var"
                ]
            )

            show_chart(fig, 350)

            if selected_predictions[
                "risk_probability"
            ].notna().any():

                fig = go.Figure(go.Scatter(
                    x=selected_predictions[
                        "elapsed_seconds"
                    ],
                    y=selected_predictions[
                        "risk_probability"
                    ],
                    fill="tozeroy",
                    fillcolor="rgba(131,168,237,0.12)",
                    line=dict(
                        color=BLUE,
                        width=3
                    )
                ))

                fig.update_layout(
                    title="Predicted Alert Probability",
                    xaxis_title="Zaman (s)",
                    yaxis_title="Model Olasılığı"
                )

                fig.update_yaxes(range=[0, 1.05])

                show_chart(fig, 300)

            st.divider()

            st.subheader(
                "Digital-to-Optical Simulation"
            )

            optical_profiles = load_profiles()

            optical_profiles = optical_profiles[
                optical_profiles["profile_name"]
                == "Optogenetic Model"
            ]

            if optical_profiles.empty:

                st.warning(
                    "Optogenetik profil bulunamadı."
                )

            else:

                optical_profile = (
                    optical_profiles.iloc[0].to_dict()
                )

                optical_activation = []

                for alert in selected_predictions[
                    "predicted_alert"
                ]:

                    result = simulate_neural_response(
                        temperature=20.0,
                        profile=optical_profile,
                        light_intensity=0.8 if alert else 0.0
                    )

                    optical_activation.append(
                        result["channel_activation"]
                    )

                fig = go.Figure(go.Scatter(
                    x=selected_predictions[
                        "elapsed_seconds"
                    ],
                    y=optical_activation,
                    fill="tozeroy",
                    fillcolor="rgba(182,154,245,0.18)",
                    line=dict(
                        color=PURPLE,
                        width=3
                    )
                ))

                fig.update_layout(
                    title="Model Kontrollü Varsayımsal "
                          "Optik Aktivasyon",
                    xaxis_title="Zaman (s)",
                    yaxis_title="Model Kanal Aktivasyonu"
                )

                fig.update_yaxes(range=[0, 1.05])

                show_chart(fig, 350)

                st.info(
                    "Kayıtlı dijital uyarı tahminleri, "
                    "varsayımsal optik uyaran girdisine "
                    "dönüştürülmektedir. Bu işlem gerçek "
                    "bir biyolojik müdahale değildir."
                )

    with tab4:

        st.dataframe(
            readings,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "Deney Verilerini CSV Olarak İndir",
            data=readings.to_csv(index=False),
            file_name=(
                f"nocis_experiment_{experiment_id}.csv"
            ),
            mime="text/csv"
        )


# =========================================================
# 04 - MACHINE LEARNING ANALYTICS
# =========================================================

elif page == "ML Analytics":

    section(
        "MODULE 04 / INTELLIGENT CLASSIFICATION",
        "Machine Learning Analytics",
        "Model performansı, hata analizi ve "
        "karşılaştırmalı deney sonuçları."
    )

    models = load_models()

    if models.empty:

        st.warning("Model sonuçları bulunamadı.")
        st.stop()

    best = models.iloc[0]

    show_cards([
        (
            "✦",
            "BEST F1 MODEL",
            best["model_name"],
            "Highest F1-score"
        ),
        (
            "◎",
            "ACCURACY",
            format_percent(best["accuracy"]),
            "Overall accuracy"
        ),
        (
            "⌁",
            "RECALL",
            format_percent(best["recall"]),
            "Positive detection rate"
        ),
        (
            "◈",
            "F1-SCORE",
            format_percent(best["f1_score"]),
            "Precision-recall balance"
        )
    ])

    tab1, tab2, tab3 = st.tabs([
        "Model Performance",
        "Error Analysis",
        "Confusion Matrix"
    ])

    with tab1:

        display = models[[
            "model_name",
            "accuracy",
            "precision_score",
            "recall",
            "f1_score"
        ]].copy()

        display.columns = [
            "Model",
            "Accuracy",
            "Precision",
            "Recall",
            "F1-score"
        ]

        st.dataframe(
            display.style.format({
                "Accuracy": "{:.2%}",
                "Precision": "{:.2%}",
                "Recall": "{:.2%}",
                "F1-score": "{:.2%}"
            }),
            width="stretch",
            hide_index=True
        )

        melted = display.melt(
            id_vars="Model",
            var_name="Metric",
            value_name="Score"
        )

        fig = px.bar(
            melted,
            x="Model",
            y="Score",
            color="Metric",
            barmode="group",
            color_discrete_sequence=PALETTE,
            title="Comparative Model Performance"
        )

        fig.update_yaxes(
            range=[0, 1.05],
            tickformat=".0%"
        )

        show_chart(fig, 460)

        st.download_button(
            "Model Sonuçlarını CSV Olarak İndir",
            data=display.to_csv(index=False),
            file_name="nocis_model_performance.csv",
            mime="text/csv"
        )

    with tab2:

        errors = []

        for model in models.to_dict("records"):

            details = model["evaluation_details"]

            errors.append({
                "Model": model["model_name"],
                "False Negative": details.get(
                    "false_negative", 0
                ),
                "False Positive": details.get(
                    "false_positive", 0
                )
            })

        error_df = pd.DataFrame(errors)

        error_df["Total Errors"] = (
            error_df["False Negative"]
            + error_df["False Positive"]
        )

        st.dataframe(
            error_df,
            width="stretch",
            hide_index=True
        )

        left, right = st.columns(2)

        with left:

            fig = px.bar(
                error_df,
                x="Model",
                y="False Negative",
                title="Kaçırılan Uyarılar",
                text="False Negative",
                color_discrete_sequence=[RED]
            )

            fig.update_traces(
                textposition="outside",
                cliponaxis=False
            )

            show_chart(fig, 380)

        with right:

            fig = px.bar(
                error_df,
                x="Model",
                y="False Positive",
                title="Yanlış Alarmlar",
                text="False Positive",
                color_discrete_sequence=[GOLD]
            )

            fig.update_traces(
                textposition="outside",
                cliponaxis=False
            )

            show_chart(fig, 380)

        st.info(
            "Daha yüksek Recall, daha fazla uyarının "
            "yakalanmasını sağlayabilir. Ancak yanlış "
            "alarm oranları da değerlendirilmelidir."
        )

    with tab3:

        options = dict(zip(
            models["model_id"],
            models["model_name"]
        ))

        selected_id = st.selectbox(
            "Model Seç",
            list(options.keys()),
            format_func=lambda x: options[x]
        )

        selected = models[
            models["model_id"] == selected_id
        ].iloc[0]

        details = selected["evaluation_details"]

        tn = details.get("true_negative", 0)
        fp = details.get("false_positive", 0)
        fn = details.get("false_negative", 0)
        tp = details.get("true_positive", 0)

        matrix = [
            [tn, fp],
            [fn, tp]
        ]

        fig = go.Figure(go.Heatmap(
            z=matrix,
            x=["Uyarı Yok", "Uyarı Var"],
            y=["Uyarı Yok", "Uyarı Var"],
            text=matrix,
            texttemplate="%{text}",
            textfont=dict(size=22),
            colorscale=[
                [0, "#191528"],
                [0.5, "#7659AB"],
                [1, "#CBB4F5"]
            ],
            showscale=True
        ))

        fig.update_layout(
            title=selected["model_name"],
            xaxis_title="Model Tahmini",
            yaxis_title="Referans Etiket"
        )

        fig.update_yaxes(autorange="reversed")

        show_chart(fig, 430)

        show_cards([
            (
                "✓",
                "TRUE POSITIVE",
                format_number(tp),
                "Doğru uyarı"
            ),
            (
                "✓",
                "TRUE NEGATIVE",
                format_number(tn),
                "Doğru negatif"
            ),
            (
                "!",
                "FALSE POSITIVE",
                format_number(fp),
                "Yanlış alarm"
            ),
            (
                "!",
                "FALSE NEGATIVE",
                format_number(fn),
                "Kaçırılan uyarı"
            )
        ])

        st.caption(
            "Test grubu sayısı: "
            f"{details.get('testing_groups', 'N/A')}"
            " | Eğitim-test grup çakışması: "
            f"{details.get('group_overlap', 'N/A')}"
        )

    st.warning(
        "Sonuçlar sentetik veriler ve tek bir "
        "grup tabanlı eğitim-test ayrımı üzerinden "
        "elde edilmiştir. Klinik geçerlilik göstermez."
    )


# =========================================================
# 05 - SCIENTIFIC FOUNDATION
# =========================================================

elif page == "Scientific Foundation":

    section(
        "MODULE 05 / SCIENTIFIC RESEARCH",
        "Scientific Foundation",
        "NOCIS'in bilimsel motivasyonu, mimarisi "
        "ve araştırma kaynakları."
    )

    st.markdown("""
<div class="hero">
<div class="eyebrow">THE ORIGIN OF NOCIS</div>
<h2>When biological perception is absent.</h2>
<p class="hero-description">
Biyolojik koruyucu duyusal mekanizmaların
eksik olduğu bir senaryoda, çevresel veriler
üzerinden alternatif dijital uyarılar
üretilebilir mi?
<br><br>
NOCIS bu sorudan yola çıkan hesaplamalı
bir mühendislik araştırmasıdır.
</p>
<div class="version-label">
SCIENCE × ENGINEERING
</div>
</div>
""", unsafe_allow_html=True)

    st.subheader("Scientific Pillars")

    show_cards([
        (
            "01",
            "CIPA",
            "Sensory Loss",
            "Koruyucu duyusal işlevlerin eksikliği"
        ),
        (
            "02",
            "ION CHANNELS",
            "Perception",
            "Termal uyaranların algılanması"
        ),
        (
            "03",
            "OPTOGENETICS",
            "Activation",
            "Işığa duyarlı iyon kanalı araştırmaları"
        )
    ])

    st.divider()

    st.subheader("Araştırma Sorusu")

    st.markdown("""
Eksik, gürültülü veya gecikmeli sensör ölçümleri
karşısında makine öğrenmesi tabanlı uyarı
sistemleri, geleneksel eşik tabanlı sistemlerden
daha başarılı olabilir mi?
""")

    st.subheader("System Architecture")

    st.markdown("""
<div class="insight-panel">
<div class="eyebrow">BIDIRECTIONAL DATA FLOW</div>
Synthetic Data Generation<br>
↓<br>
PostgreSQL — Experimental Data Storage<br>
↓<br>
Python — Feature Engineering<br>
↓<br>
Machine Learning & Baseline Comparison<br>
↓<br>
PostgreSQL — Predictions & Model Results<br>
↓<br>
NOCIS Research Dashboard
</div>
""", unsafe_allow_html=True)

    st.subheader("Bilimsel Sınırlılıklar")

    st.markdown("""
- Veriler kontrollü sentetik deneylerden üretilmiştir.
- Nöron modelleri fenomenolojik benzetimlerdir.
- Kullanılan eşikler klinik güvenlik sınırları değildir.
- Optik uyaran modeli varsayımsaldır.
- Sistem gerçek hasta riskini tahmin etmez.
- Klinik teşhis veya tedavi amacı taşımaz.
- Model sonuçları bağımsız klinik verilerle
  doğrulanmamıştır.
""")

    st.divider()

    st.markdown("""
<div class="section-heading">
RESEARCH LIBRARY
</div>
""", unsafe_allow_html=True)

    st.subheader("Bilimsel Kaynak Kütüphanesi")

    sources = query("""
        SELECT *
        FROM research_sources
        ORDER BY publication_year;
    """)

    for source in sources.to_dict("records"):

        with st.container(border=True):

            st.markdown(
                f"### {source['title']}"
            )

            st.caption(
                f"{source['publication_year']} | "
                f"{source['source_type']}"
            )

            if source["authors"]:

                st.write(
                    f"Yazar / Kurum: "
                    f"{source['authors']}"
                )

            st.write(source["description"])

            st.markdown(
                f"[Bilimsel Kaynağı İncele]"
                f"({source['source_url']})"
            )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
<div style="
    color:#D8BEFF;
    letter-spacing:7px;
    font-size:23px;
    font-weight:600;">
NOCIS
</div>
<p style="
    color:#B5A0D4;
    font-style:italic;">
Beyond biological perception.
</p>
<p style="
    color:#DFCDEF;
    font-size:14px;">
Designed & Developed by Pelin Surun
</p>
Software Engineering — Biruni University<br>
Database Management Systems Research Project<br>
PostgreSQL · Machine Learning · Computational Neuroscience
<br><br>
Educational Research Prototype | 2026
</div>
""", unsafe_allow_html=True)
