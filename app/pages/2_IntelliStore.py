
import sys
from pathlib import Path

import streamlit as st
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.intellistore.inference import predict_spoilage

st.set_page_config(
    page_title="IntelliStore | FreshGuard AI",
    page_icon="🌡️",
    layout="wide"
)

# ---------------- FUTURISTIC UI THEME ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 75% 5%, rgba(33, 105, 190, .16), transparent 35%),
        radial-gradient(ellipse at 10% 45%, rgba(0, 190, 210, .09), transparent 35%),
        linear-gradient(135deg, #07111f 0%, #0a1729 50%, #080f1c 100%);
    color: #eaf5ff;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #eff8ff !important;
}

p, label, .stMarkdown {
    color: #bdcede;
}

[data-testid="stSidebar"] {
    background: #081321;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(19, 43, 69, .85), rgba(12, 28, 48, .75));
    border: 1px solid rgba(80, 180, 255, .22);
    border-radius: 15px;
    padding: 18px;
    transition: .3s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(67, 210, 255, .65);
    box-shadow: 0 0 25px rgba(30, 160, 255, .12);
    transform: translateY(-3px);
}

div[data-testid="stMetricLabel"] {
    color: #9eb9d4 !important;
}

div[data-testid="stMetricValue"] {
    color: #e5f7ff !important;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(100deg, #087fbd, #16c5d5);
    color: #041522;
    border: 1px solid rgba(100, 225, 255, .4);
    border-radius: 11px;
    font-weight: 700;
    padding: .7rem 1.4rem;
    transition: all .25s ease;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(100deg, #16b9e8, #54e9e2);
    box-shadow: 0 0 22px rgba(29, 199, 235, .3);
    transform: translateY(-2px);
    color: #041522;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: rgba(15, 35, 58, .9);
    border-color: rgba(91, 171, 220, .3);
    border-radius: 10px;
}

div[data-baseweb="select"] *,
div[data-baseweb="input"] input {
    color: #eaf5ff !important;
}

.stNumberInput button {
    color: #72dff4 !important;
}

.stForm {
    background: rgba(13, 31, 52, .62);
    border: 1px solid rgba(70, 160, 220, .2);
    border-radius: 19px;
    padding: 22px;
    transition: .3s ease;
}

.stForm:hover {
    border-color: rgba(70, 200, 245, .4);
    box-shadow: 0 12px 35px rgba(0, 130, 220, .08);
}

.glass-panel {
    background: linear-gradient(145deg, rgba(20, 48, 76, .78), rgba(10, 25, 43, .82));
    border: 1px solid rgba(76, 175, 230, .25);
    border-radius: 19px;
    padding: 23px;
    margin-bottom: 16px;
    transition: all .3s ease;
}

.glass-panel:hover {
    transform: translateY(-4px);
    border-color: rgba(70, 210, 255, .55);
    box-shadow: 0 12px 35px rgba(0, 150, 230, .13);
}

.section-eyebrow {
    color: #55cce8;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(30px, 4vw, 49px);
    font-weight: 700;
    line-height: 1.12;
    letter-spacing: -1.8px;
    color: #f0f8ff;
    margin: 17px 0;
}

.hero-title span {
    background: linear-gradient(90deg, #48d8ed, #8eaeff, #b7a0ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    color: #a9bfd3;
    font-size: 14px;
    line-height: 1.8;
    max-width: 570px;
}

.engine-status {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    padding: 7px 12px;
    border: 1px solid rgba(66, 210, 230, .3);
    border-radius: 30px;
    background: rgba(19, 129, 160, .12);
    color: #83e7ed;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 14px;
}

.status-dot {
    width: 7px;
    height: 7px;
    background: #54f2cb;
    border-radius: 50%;
    box-shadow: 0 0 10px #54f2cb;
    animation: statusPulse 1.8s infinite;
}

@keyframes statusPulse {
    50% { opacity: .35; box-shadow: 0 0 2px #54f2cb; }
}

/* ---------------- STORAGE CHAMBER HOLOGRAM ---------------- */

.storage-hero {
    display: grid;
    grid-template-columns: 1.05fr .95fr;
    align-items: center;
    gap: 15px;
    min-height: 365px;
    padding: 28px 32px;
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(79, 171, 235, .28);
    border-radius: 24px;
    background:
        radial-gradient(ellipse at 75% 50%, rgba(29, 139, 218, .16), transparent 43%),
        linear-gradient(120deg, rgba(12, 29, 49, .96), rgba(12, 37, 60, .85));
    box-shadow: 0 15px 55px rgba(0, 0, 0, .2);
}

.storage-hero:after {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    background: linear-gradient(110deg, transparent 30%, rgba(95, 211, 255, .035) 50%, transparent 70%);
}

.hero-copy {
    position: relative;
    z-index: 2;
}

.storage-stage {
    position: relative;
    height: 305px;
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 800px;
}

.chamber-grid {
    position: absolute;
    width: 310px;
    height: 210px;
    bottom: 12px;
    background-image:
        linear-gradient(rgba(65, 177, 240, .13) 1px, transparent 1px),
        linear-gradient(90deg, rgba(65, 177, 240, .13) 1px, transparent 1px);
    background-size: 22px 22px;
    transform: perspective(250px) rotateX(58deg);
    mask-image: linear-gradient(to top, black, transparent);
}

.chamber {
    width: 190px;
    height: 238px;
    position: relative;
    z-index: 2;
    border: 1px solid rgba(101, 222, 255, .65);
    border-radius: 13px;
    background: linear-gradient(110deg, rgba(40, 145, 204, .12), rgba(31, 91, 153, .06));
    box-shadow:
        inset 0 0 28px rgba(57, 189, 255, .13),
        0 0 30px rgba(33, 171, 255, .14),
        0 0 65px rgba(33, 171, 255, .08);
    transform: rotateY(-7deg);
    animation: chamberFloat 5s ease-in-out infinite;
}

.chamber:before,
.chamber:after {
    content: "";
    position: absolute;
    top: 0;
    bottom: 0;
    width: 5px;
    background: rgba(92, 213, 255, .28);
    box-shadow: 0 0 12px rgba(92, 213, 255, .4);
}

.chamber:before { left: 0; }
.chamber:after { right: 0; }

.chamber-top {
    height: 13px;
    background: rgba(90, 209, 255, .23);
    border-bottom: 1px solid rgba(90, 209, 255, .6);
}

.shelf {
    height: 1px;
    margin: 52px 13px 0;
    background: linear-gradient(90deg, transparent, #5bdcff, transparent);
    box-shadow: 0 0 8px #43caff;
    position: relative;
}

.shelf-food {
    position: absolute;
    bottom: 5px;
    width: 100%;
    display: flex;
    justify-content: space-evenly;
    font-size: 25px;
    filter: drop-shadow(0 0 7px rgba(91, 220, 255, .35));
}

.shelf:nth-of-type(3) {
    margin-top: 45px;
}

.chamber-light {
    position: absolute;
    left: 8px;
    right: 8px;
    height: 2px;
    top: 50%;
    background: #79efff;
    box-shadow: 0 0 14px 3px rgba(63, 213, 255, .7);
    animation: chamberScan 3.5s ease-in-out infinite;
    opacity: .7;
}

.sensor-orbit {
    position: absolute;
    border: 1px solid rgba(85, 204, 255, .24);
    border-radius: 50%;
    width: 265px;
    height: 265px;
    transform: rotateX(68deg) rotateZ(-18deg);
    animation: orbitSpin 18s linear infinite;
}

.sensor-orbit.two {
    width: 305px;
    height: 305px;
    border-style: dashed;
    border-color: rgba(144, 139, 255, .24);
    animation-direction: reverse;
    animation-duration: 27s;
}

.sensor-orbit.three {
    width: 225px;
    height: 225px;
    border-color: rgba(75, 220, 225, .2);
    transform: rotateY(68deg) rotateZ(20deg);
}

.sensor-tag {
    position: absolute;
    z-index: 4;
    padding: 8px 11px;
    background: rgba(7, 24, 42, .92);
    border: 1px solid rgba(82, 201, 246, .42);
    border-radius: 9px;
    color: #8ce8ff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 10px;
    letter-spacing: .5px;
    box-shadow: 0 0 18px rgba(39, 174, 230, .12);
    animation: tagFloat 4s ease-in-out infinite;
}

.sensor-tag.temp {
    top: 26px;
    left: 0;
}

.sensor-tag.humidity {
    top: 85px;
    right: -3px;
    animation-delay: .8s;
}

.sensor-tag.co2 {
    bottom: 32px;
    left: 2px;
    animation-delay: 1.5s;
}

.chamber-label {
    position: absolute;
    bottom: 0;
    color: #75cce9;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 2px;
}

@keyframes chamberFloat {
    0%, 100% { transform: translateY(0) rotateY(-7deg); }
    50% { transform: translateY(-8px) rotateY(-7deg); }
}

@keyframes chamberScan {
    0%, 100% { top: 20%; opacity: .2; }
    50% { top: 80%; opacity: .9; }
}

@keyframes orbitSpin {
    to { transform: rotateX(68deg) rotateZ(342deg); }
}

@keyframes tagFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-6px); }
}

/* ---------------- RESULT / INFO PANELS ---------------- */

.result-card {
    background: linear-gradient(120deg, rgba(15, 62, 79, .8), rgba(13, 38, 66, .8));
    border: 1px solid rgba(68, 210, 221, .35);
    border-radius: 18px;
    padding: 24px;
    margin: 15px 0;
    box-shadow: 0 0 30px rgba(25, 180, 210, .07);
}

.result-card h2 {
    margin: 0;
    font-size: 29px;
}

.result-card p {
    margin-bottom: 0;
}

.result-card.spoiled {
    border-color: rgba(255, 157, 95, .55);
    background: linear-gradient(120deg, rgba(94, 46, 37, .45), rgba(37, 32, 48, .85));
}

.result-card.safe {
    border-color: rgba(67, 224, 187, .45);
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(75, 166, 220, .2);
    border-radius: 12px;
    overflow: hidden;
}

@media (max-width: 800px) {
    .storage-hero {
        grid-template-columns: 1fr;
        padding: 25px 20px;
    }
    .storage-stage {
        height: 320px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.html("""
<div class="storage-hero">

    <div class="hero-copy">

        <div class="section-eyebrow">
            FRESHGUARD AI / ENVIRONMENTAL INTELLIGENCE ENGINE 02
        </div>

        <div class="engine-status">
            <span class="status-dot"></span>
            INTELLISTORE MONITORING SYSTEM
        </div>

        <div class="hero-title">
            Monitor the environment.<br>
            <span>Anticipate spoilage.</span>
        </div>

        <div class="hero-description">
            Evaluate food storage conditions through environmental
            intelligence. Analyse temperature, humidity, CO₂ concentration
            and storage duration to estimate spoilage risk.
        </div>

    </div>

    <div class="storage-stage">

        <div class="chamber-grid"></div>

        <div class="sensor-orbit"></div>
        <div class="sensor-orbit two"></div>
        <div class="sensor-orbit three"></div>

        <div class="sensor-tag temp">TEMP / SENSOR 01</div>
        <div class="sensor-tag humidity">HUMIDITY / 02</div>
        <div class="sensor-tag co2">CO₂ / SENSOR 03</div>

        <div class="chamber">

            <div class="chamber-top"></div>

            <div class="shelf">
                <div class="shelf-food">
                    <span>🍎</span><span>🍇</span><span>🍋</span>
                </div>
            </div>

            <div class="shelf">
                <div class="shelf-food">
                    <span>🥭</span><span>🍌</span><span>🍅</span>
                </div>
            </div>

            <div class="chamber-light"></div>

        </div>

        <div class="chamber-label">
            ◈ SMART STORAGE / ENVIRONMENTAL SCAN
        </div>

    </div>

</div>
""")


# ---------------- MODEL SNAPSHOT ----------------

st.markdown("")

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("PREDICTION ENGINE", "SVM")

with m2:
    st.metric("TRAINING RECORDS", "250")

with m3:
    st.metric("FOOD CATEGORIES", "10")

with m4:
    st.metric("HELD-OUT ACCURACY", "85.42%")


st.markdown("")
st.markdown("""
<div class="section-eyebrow">01 / ENVIRONMENTAL INPUTS</div>
<h2 style="margin-top:8px;">Storage Monitoring Console</h2>
<p>Configure the storage environment to initiate a spoilage risk assessment.</p>
""", unsafe_allow_html=True)


# ---------------- INPUT AND MODEL PANELS ----------------

left, right = st.columns([1.45, 1], gap="large")

with left:

    st.markdown("### ◈ Configure storage conditions")

    fruit_types = [
        "Apple", "Banana", "Grapes", "Jackfruit", "Lemon",
        "Litchi", "Mango", "Papaya", "Plum", "Tomato"
    ]

    with st.form("intellistore_form"):

        fruit = st.selectbox("Food category", fruit_types)

        col1, col2 = st.columns(2)

        with col1:
            temperature = st.number_input(
                "Temperature (°C)",
                min_value=17.0,
                max_value=30.0,
                value=22.0,
                step=0.5
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=43.0,
                max_value=78.0,
                value=62.0,
                step=1.0
            )

        with col2:
            co2 = st.number_input(
                "CO₂ concentration (ppm)",
                min_value=395.0,
                max_value=420.0,
                value=402.0,
                step=1.0
            )

            days = st.number_input(
                "Storage duration (days)",
                min_value=1,
                max_value=20,
                value=6,
                step=1
            )

        submitted = st.form_submit_button(
            "◈  Analyse Storage Conditions",
            use_container_width=True
        )

    if submitted:

        try:
            result = predict_spoilage(
                fruit=fruit,
                temperature=temperature,
                humidity=humidity,
                co2=co2,
                days=days
            )

            st.session_state["intellistore_result"] = result

            st.session_state["intellistore_inputs"] = {
                "Food type": fruit,
                "Temperature (°C)": temperature,
                "Humidity (%)": humidity,
                "CO₂ (ppm)": co2,
                "Storage duration (days)": days
            }

        except Exception as error:
            st.error(f"Prediction failed: {error}")


with right:

    st.markdown("""
    <div class="glass-panel">
        <div class="section-eyebrow">ENGINE SPECIFICATIONS</div>
        <h3 style="margin-top:12px;">IntelliStore / SVM</h3>
        <p>Environmental food spoilage prediction system</p>
        <hr style="border-color:rgba(100,180,220,.2);">
        <p><b>Algorithm</b><br>Linear Support Vector Machine</p>
        <p><b>Training dataset</b><br>250 laboratory observations</p>
        <p><b>Food categories</b><br>10 fruits and vegetables</p>
        <p><b>Input variables</b><br>5 environmental and food-specific features</p>
        <p><b>Held-out test accuracy</b><br>85.42%</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="glass-panel">
        <div class="section-eyebrow">PROCESSING PIPELINE</div>
        <p>01 &nbsp; Food category encoding</p>
        <p>02 &nbsp; Environmental feature processing</p>
        <p>03 &nbsp; SVM classification</p>
        <p>04 &nbsp; Spoilage probability estimation</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Research prototype trained on a small laboratory-based dataset. "
        "Further validation on larger real-world datasets is necessary."
    )


# ---------------- PREDICTION RESULTS ----------------

if "intellistore_result" in st.session_state:

    result = st.session_state["intellistore_result"]
    inputs = st.session_state["intellistore_inputs"]

    st.divider()

    st.markdown("""
    <div class="section-eyebrow">02 / DIAGNOSTIC OUTPUT</div>
    <h2 style="margin-top:8px;">Storage Assessment Report</h2>
    """, unsafe_allow_html=True)

    prediction = result["prediction"]

    result_class = "safe" if prediction == "Not Spoiled" else "spoiled"

    st.html(f"""
    <div class="result-card {result_class}">
        <div class="section-eyebrow">INTELLISTORE PREDICTION</div>
        <h2>{prediction}</h2>
        <p>Predicted storage outcome for the submitted environmental conditions.</p>
    </div>
    """)

    metric1, metric2 = st.columns(2)

    with metric1:
        st.metric(
            "Prediction confidence",
            f"{result['confidence']:.2f}%"
        )

    with metric2:
        st.metric(
            "Estimated spoilage probability",
            f"{result['spoiled_probability']:.2f}%"
        )

    st.markdown("### Environmental input summary")

    st.dataframe(
        pd.DataFrame(
            list(inputs.items()),
            columns=["Parameter", "Input value"]
        ),
        hide_index=True,
        use_container_width=True
    )

    st.info(
        "These are model estimates, not food-safety measurements or guarantees. "
        "Do not use this prediction alone to determine whether food is safe to consume."
    )

    if st.button("↻  Reset analysis"):

        st.session_state.pop("intellistore_result", None)
        st.session_state.pop("intellistore_inputs", None)
        st.rerun()


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px 0 5px;">
    <div class="section-eyebrow">FRESHGUARD AI</div>
    <p style="font-size:12px; color:#7896ae;">
        INTELLISTORE — ENVIRONMENTAL FOOD SPOILAGE PREDICTION
    </p>
</div>
""", unsafe_allow_html=True)


