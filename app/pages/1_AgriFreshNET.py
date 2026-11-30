
import sys
from pathlib import Path

import streamlit as st
import plotly.graph_objects as go
from PIL import Image

# Make the repository root importable
ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

from src.agrifreshnet.inference import predict_image

CHECKPOINT_PATH = ROOT_DIR / "models" / "custom_cnn" / "custom_cnn_best.pth"


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AgriFreshNET | FreshGuard AI",
    page_icon="🍃",
    layout="wide"
)


# ---------------- DESIGN SYSTEM ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 8% 0%, rgba(0,190,150,0.13), transparent 34%),
        radial-gradient(ellipse at 95% 18%, rgba(0,150,220,0.12), transparent 32%),
        #07111c;
    color: #edf8f7;
}

.block-container {
    padding-top: 2.2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3, h4 {
    color: #f1fbfa !important;
    letter-spacing: -0.5px;
}

p, label, .stMarkdown {
    color: #b5c9cb;
}

/* ---------------- HERO ---------------- */

.hero-card {
    position: relative;
    overflow: hidden;
    padding: 30px 34px;
    border-radius: 24px;
    background:
        linear-gradient(115deg, rgba(15,48,53,0.90), rgba(12,30,48,0.88));
    border: 1px solid rgba(74,208,188,0.23);
    margin-bottom: 25px;
    animation: heroGlow 5s ease-in-out infinite alternate;
}

.hero-card:after {
    content: "◈";
    position: absolute;
    right: 38px;
    top: 10px;
    font-size: 145px;
    color: rgba(33,224,192,0.055);
    pointer-events: none;
}

.hero-layout {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    position: relative;
    z-index: 1;
}

.hero-copy {
    flex: 1.3;
    min-width: 0;
}

.page-eyebrow {
    color: #20e6c1;
    letter-spacing: 3px;
    font-size: 10px;
    font-weight: 800;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.engine-status {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 7px 12px;
    border-radius: 30px;
    background: rgba(0,224,177,0.09);
    border: 1px solid rgba(0,224,177,0.22);
    color: #55edc8;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.status-dot {
    height: 7px;
    width: 7px;
    border-radius: 50%;
    background: #27e9ac;
    box-shadow: 0 0 10px #27e9ac;
    animation: statusPulse 1.8s ease-in-out infinite;
}

.hero-title {
    font-size: clamp(30px,4vw,43px);
    line-height: 1.1;
    font-weight: 800;
    color: #f3fffd;
    letter-spacing: -1.8px;
    margin: 17px 0 12px;
}

.hero-title span {
    background: linear-gradient(90deg,#36f0c5,#53cfff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    font-size: 14px;
    color: #b1c9ca;
    max-width: 650px;
    line-height: 1.8;
}

/* ---------------- HOLOGRAPHIC SCANNER ---------------- */

.hologram-stage {
    flex: 0.8;
    min-width: 230px;
    height: 245px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 700px;
}

.holo-grid {
    position: absolute;
    width: 235px;
    height: 110px;
    bottom: 13px;
    background-image:
        linear-gradient(rgba(35,229,207,0.16) 1px, transparent 1px),
        linear-gradient(90deg,rgba(35,229,207,0.16) 1px, transparent 1px);
    background-size: 19px 19px;
    transform: perspective(170px) rotateX(62deg);
    mask-image: linear-gradient(to top,black,transparent);
}

.holo-ring {
    position: absolute;
    width: 185px;
    height: 185px;
    border: 1px solid rgba(44,235,207,0.42);
    border-radius: 50%;
    box-shadow:
        0 0 16px rgba(35,225,200,0.12),
        inset 0 0 18px rgba(35,225,200,0.08);
}

.holo-ring.one {
    transform: rotateX(68deg) rotateZ(0deg);
    animation: holoSpin 9s linear infinite;
}

.holo-ring.two {
    width: 155px;
    height: 155px;
    border-color: rgba(66,194,255,0.48);
    animation: holoSpinReverse 12s linear infinite;
}

.holo-ring.three {
    width: 210px;
    height: 210px;
    border-style: dashed;
    border-color: rgba(53,231,204,0.23);
    animation: holoSpin 18s linear infinite;
}

.holo-core {
    position: relative;
    z-index: 2;
    width: 115px;
    height: 115px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    background: radial-gradient(
        circle,
        rgba(30,208,190,0.18),
        rgba(13,54,72,0.25) 65%,
        transparent
    );
    box-shadow: 0 0 40px rgba(27,224,196,0.16);
    animation: holoFloat 3.5s ease-in-out infinite;
}

.holo-food {
    font-size: 65px;
    filter:
        drop-shadow(0 0 9px rgba(63,255,220,0.6))
        drop-shadow(0 0 22px rgba(33,205,255,0.25));
}

.holo-scanline {
    position: absolute;
    z-index: 3;
    left: 20%;
    right: 20%;
    height: 2px;
    top: 25%;
    background: #55ffe1;
    box-shadow:
        0 0 8px #55ffe1,
        0 0 20px #00e9ca;
    animation: scanMove 3s ease-in-out infinite;
}

.holo-label {
    position: absolute;
    bottom: 0;
    color: #52eccc;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 2px;
    text-shadow: 0 0 10px rgba(40,255,213,0.7);
}

.holo-coordinate {
    position: absolute;
    top: 22px;
    right: 0;
    color: rgba(115,226,220,0.7);
    font-size: 9px;
    letter-spacing: 1px;
}

/* ---------------- GLASS PANELS ---------------- */

.glass-panel {
    background: linear-gradient(
        145deg,
        rgba(25,52,62,0.75),
        rgba(13,31,45,0.78)
    );
    border: 1px solid rgba(115,190,194,0.17);
    border-radius: 20px;
    padding: 23px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.13);
    backdrop-filter: blur(15px);
    min-height: 100%;
}

.panel-heading {
    color: #f0fbfa;
    font-size: 17px;
    font-weight: 750;
    margin-bottom: 5px;
}

.panel-subtitle {
    color: #8faeb1;
    font-size: 12px;
    margin-bottom: 20px;
}

/* ---------------- HOVER EFFECTS ---------------- */

.glass-panel,
.result-card {
    position: relative;
    overflow: hidden;
    transition:
        transform 0.3s ease,
        border-color 0.3s ease,
        box-shadow 0.3s ease,
        background 0.3s ease;
}

.glass-panel:hover,
.result-card:hover {
    transform: translateY(-6px);
    border-color: rgba(43,238,207,0.65);
    box-shadow:
        0 12px 30px rgba(0,0,0,0.25),
        0 0 22px rgba(22,230,194,0.15),
        inset 0 0 18px rgba(22,230,194,0.045);
}

.glass-panel::before,
.result-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: -120%;
    width: 65%;
    height: 100%;
    background: linear-gradient(
        110deg,
        transparent,
        rgba(77,255,220,0.08),
        transparent
    );
    transition: left 0.65s ease;
    pointer-events: none;
}

.glass-panel:hover::before,
.result-card:hover::before {
    left: 150%;
}

/* ---------------- MODEL METRICS ---------------- */

.result-value {
    color: #46e9c4;
    font-size: 25px;
    font-weight: 800;
    margin-top: 17px;
    overflow-wrap: anywhere;
}

.model-info-label {
    color: #7fa5aa;
    font-size: 10px;
    letter-spacing: 1.5px;
    font-weight: 800;
    margin-bottom: 8px;
}

.model-info-value {
    color: #d9f7f1;
    font-size: 13px;
    line-height: 1.8;
}

/* ---------------- UPLOAD AREA ---------------- */

[data-testid="stFileUploader"] {
    background: rgba(6,21,32,0.72);
    border: 1px dashed rgba(49,210,188,0.35);
    border-radius: 15px;
    padding: 13px;
}

[data-testid="stFileUploader"] section {
    background: transparent;
}

[data-testid="stFileUploader"] small {
    color: #91aeb1 !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: rgba(11,35,43,0.65);
    border: 1px dashed rgba(49,210,188,0.28);
}

[data-testid="stImage"] img {
    border-radius: 15px;
}

/* ---------------- RESULT CARDS ---------------- */

.result-card {
    height: 100%;
    min-height: 132px;
    padding: 20px;
    border-radius: 17px;
    background: linear-gradient(
        145deg,
        rgba(25,58,66,0.80),
        rgba(13,32,47,0.83)
    );
    border: 1px solid rgba(95,190,186,0.20);
    box-shadow: 0 10px 25px rgba(0,0,0,0.12);
}

.result-label {
    color: #91afb3;
    font-size: 10px;
    letter-spacing: 1.8px;
    text-transform: uppercase;
    font-weight: 750;
}

.result-heading {
    font-size: 25px;
    font-weight: 800;
    color: #f0fffc;
    letter-spacing: -0.7px;
}

.result-description {
    color: #9bb5b8;
    font-size: 13px;
    margin-top: 5px;
}

.notice-card {
    padding: 15px 18px;
    border-radius: 13px;
    background: rgba(20,153,133,0.09);
    border: 1px solid rgba(41,218,182,0.20);
    color: #b7d9d5;
    font-size: 13px;
    line-height: 1.7;
}

/* ---------------- BUTTONS ---------------- */

div.stButton > button {
    background: linear-gradient(100deg,#10c99d,#24c7d6);
    color: #061820;
    border: none;
    border-radius: 12px;
    padding: 0.65rem 1rem;
    font-weight: 800;
    letter-spacing: 0.2px;
    transition: all 0.25s ease;
}

div.stButton > button:hover {
    background: linear-gradient(100deg,#32edbc,#50d9ed);
    color: #04151c;
    box-shadow: 0 0 22px rgba(35,224,195,0.25);
    transform: translateY(-2px);
}

div.stButton > button:disabled {
    background: #24383e;
    color: #728b8f;
    border: 1px solid #314b50;
}

/* ---------------- OTHER ELEMENTS ---------------- */

hr {
    border-color: rgba(125,180,185,0.16) !important;
    margin-top: 25px;
    margin-bottom: 25px;
}

.js-plotly-plot {
    border-radius: 16px;
}

[data-testid="stCaptionContainer"] {
    color: #819da3;
}

[data-testid="stSidebar"] {
    background: #091722;
}

/* ---------------- ANIMATIONS ---------------- */

@keyframes heroGlow {
    from {
        box-shadow: 0 12px 35px rgba(0,0,0,0.2);
    }
    to {
        box-shadow:
            0 12px 35px rgba(0,0,0,0.2),
            0 0 28px rgba(0,220,190,0.13);
    }
}

@keyframes statusPulse {
    0%, 100% { opacity: 1; box-shadow: 0 0 10px #27e9ac; }
    50% { opacity: 0.45; box-shadow: 0 0 3px #27e9ac; }
}

@keyframes holoSpin {
    from { transform: rotateX(68deg) rotateZ(0deg); }
    to { transform: rotateX(68deg) rotateZ(360deg); }
}

@keyframes holoSpinReverse {
    from { transform: rotateX(68deg) rotateZ(360deg); }
    to { transform: rotateX(68deg) rotateZ(0deg); }
}

@keyframes holoFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-10px); }
}

@keyframes scanMove {
    0%, 100% { top: 23%; opacity: 0.35; }
    50% { top: 75%; opacity: 1; }
}

/* ---------------- RESPONSIVE ---------------- */

@media (max-width: 700px) {

    .block-container {
        padding-top: 1rem;
    }

    .hero-card {
        padding: 23px 20px;
    }

    .hero-card:after {
        font-size: 90px;
        right: 15px;
    }

    .hero-layout {
        flex-direction: column;
        align-items: flex-start;
    }

    .hologram-stage {
        width: 100%;
        min-width: 0;
        height: 220px;
    }

    .glass-panel {
        padding: 17px;
    }

    .result-card {
        min-height: 105px;
    }

    .result-value {
        font-size: 20px;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero-card">
    <div class="hero-layout">

        <div class="hero-copy">

            <div class="page-eyebrow">
                FRESHGUARD AI / VISION INTELLIGENCE ENGINE 01
            </div>

            <div class="engine-status">
                <span class="status-dot"></span>
                AGRIFRESHNET ENGINE
            </div>

            <div class="hero-title">
                See the freshness.<br>
                <span>Understand the quality.</span>
            </div>

            <div class="hero-description">
                Analyse food images using a 24-class convolutional
                neural network. Identify food categories and estimate
                freshness through visual intelligence.
            </div>

        </div>

        <div class="hologram-stage">

            <div class="holo-coordinate">
                VISUAL SCAN / 224 PX
            </div>

            <div class="holo-grid"></div>

            <div class="holo-ring one"></div>
            <div class="holo-ring two"></div>
            <div class="holo-ring three"></div>

            <div class="holo-core">
                <div class="holo-food">🍎</div>
            </div>

            <div class="holo-scanline"></div>

            <div class="holo-label">
                ◈ FOOD SCAN ACTIVE
            </div>

        </div>

    </div>
</div>
""", unsafe_allow_html=True)


# ---------------- MODEL OVERVIEW ----------------

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown("""
    <div class="glass-panel">
        <div class="page-eyebrow">MODEL ARCHITECTURE</div>
        <div class="result-value">CNN</div>
        <div class="panel-subtitle">Custom Convolutional Neural Network</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown("""
    <div class="glass-panel">
        <div class="page-eyebrow">CLASSIFICATION SPACE</div>
        <div class="result-value">24</div>
        <div class="panel-subtitle">Food and freshness combinations</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown("""
    <div class="glass-panel">
        <div class="page-eyebrow">INPUT RESOLUTION</div>
        <div class="result-value">224 × 224</div>
        <div class="panel-subtitle">Standardised image dimensions</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()


# ---------------- IMAGE ANALYSIS WORKSPACE ----------------

st.markdown(
    '<div class="page-eyebrow">01 / ANALYSIS WORKSPACE</div>',
    unsafe_allow_html=True
)

st.markdown("## Visual Inspection")
st.markdown(
    "Upload a clear image of a single food item to initiate the analysis."
)

left, right = st.columns([1.08, 0.92], gap="large")


# ---------------- IMAGE INPUT ----------------

with left:

    st.markdown("""
    <div class="panel-heading">◈ Image Input</div>
    <div class="panel-subtitle">
        Provide the sample for visual assessment
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload a food image",
        type=["jpg", "jpeg", "png", "webp"],
        help="Upload a clear image of one food item."
    )

    if uploaded_file is not None:

        try:
            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Uploaded sample · Ready for analysis",
                use_container_width=True
            )

            st.markdown("""
            <div class="notice-card">
                <b style="color:#49e8c4;">IMAGE RECEIVED</b><br>
                Your image has been loaded successfully and is ready
                for the prediction engine.
            </div>
            """, unsafe_allow_html=True)

        except Exception:
            st.error("Unable to read this image. Please upload a valid image.")
            uploaded_file = None

    else:

        st.markdown("""
        <div class="glass-panel" style="text-align:center;padding:45px 20px;">
            <div style="font-size:48px;margin-bottom:15px;">🥑 🍎 🍊</div>
            <div style="color:#48e9c5;font-size:17px;font-weight:800;">
                Awaiting Image Input
            </div>
            <div style="color:#8eaaae;font-size:12px;margin-top:10px;">
                Upload a food image to activate visual analysis.
            </div>
            <div style="color:#6d8d94;font-size:10px;margin-top:22px;">
                JPG · JPEG · PNG · WEBP
            </div>
        </div>
        """, unsafe_allow_html=True)


# ---------------- PREDICTION ENGINE ----------------

with right:

    st.markdown("""
    <div class="panel-heading">◈ Prediction Engine</div>
    <div class="panel-subtitle">
        AgriFreshNET · Custom CNN inference system
    </div>

    <div class="glass-panel">
        <div class="page-eyebrow">ENGINE CONFIGURATION</div>
        <div style="font-size:19px;font-weight:800;color:#e9fffb;">
            AgriFreshNET / CNN
        </div>
        <div style="color:#8eaaae;font-size:12px;margin-top:7px;">
            Visual food quality classification
        </div>
        <hr>
        <div class="model-info-label">PROCESSING PIPELINE</div>
        <div class="model-info-value">
            <span style="color:#40e4bf;">01</span> &nbsp; Image preprocessing<br>
            <span style="color:#40e4bf;">02</span> &nbsp; CNN feature extraction<br>
            <span style="color:#40e4bf;">03</span> &nbsp; 24-class prediction<br>
            <span style="color:#40e4bf;">04</span> &nbsp; Confidence estimation
        </div>
        <hr>
        <div class="model-info-label">OUTPUT PARAMETERS</div>
        <div class="model-info-value">
            Food category · Freshness stage · Prediction confidence
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    analyse_button = st.button(
        "◈  Analyse Food Freshness",
        use_container_width=True,
        disabled=uploaded_file is None
    )

    if analyse_button and uploaded_file is not None:

        if not CHECKPOINT_PATH.exists():

            st.error(
                "Model checkpoint not found. "
                "Please verify the checkpoint location."
            )

        else:

            try:
                with st.spinner(
                    "AgriFreshNET is analysing visual characteristics..."
                ):

                    image = Image.open(uploaded_file).convert("RGB")

                    prediction = predict_image(
                        image,
                        str(CHECKPOINT_PATH)
                    )

                st.session_state["agrifreshnet_result"] = prediction

            except Exception as error:
                st.error(f"Prediction failed: {error}")


# ---------------- RESULTS ----------------

prediction = st.session_state.get("agrifreshnet_result")

if prediction is not None:

    st.divider()

    st.markdown("""
    <div class="page-eyebrow">02 / ANALYSIS OUTPUT</div>
    <div class="result-heading">Freshness Assessment</div>
    <div class="result-description">
        AgriFreshNET has completed the visual classification.
    </div>
    """, unsafe_allow_html=True)

    freshness = prediction["freshness_stage"]

    if freshness == "Fresh":
        status_color = "#35e6a8"
        status_message = "The model classified this sample as Fresh."
        status_symbol = "✦"

    elif freshness == "Nearing Spoilage":
        status_color = "#f2c75c"
        status_message = "The model classified this sample as Nearing Spoilage."
        status_symbol = "◈"

    else:
        status_color = "#ff7585"
        status_message = "The model classified this sample as Spoiled."
        status_symbol = "!"

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Food Category</div>
                <div class="result-value">{prediction["food_type"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Freshness Status</div>
                <div style="color:{status_color};font-size:21px;
                font-weight:800;margin-top:17px;overflow-wrap:anywhere;">
                    {status_symbol} {freshness}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Prediction Confidence</div>
                <div class="result-value">
                    {prediction["confidence"]:.2f}%
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.markdown(
        f"""
        <div class="notice-card">
            <b style="color:{status_color};">
                {status_symbol} &nbsp; CLASSIFICATION RESULT
            </b><br>
            {status_message}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # Confidence visualisation
    chart_col, detail_col = st.columns([1.05, 0.95], gap="large")

    confidence = prediction["confidence"]

    with chart_col:

        st.markdown("""
        <div class="panel-heading">Confidence Visualisation</div>
        <div class="panel-subtitle">
            Predicted class probability
        </div>
        """, unsafe_allow_html=True)

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=confidence,
            number={
                "suffix": "%",
                "font": {
                    "color": "#eafffa",
                    "size": 36
                }
            },
            title={
                "text": "MODEL CONFIDENCE",
                "font": {
                    "color": "#9bb8bb",
                    "size": 12
                }
            },
            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickcolor": "#91aaa5",
                    "tickfont": {"color": "#91aaa5"}
                },
                "bar": {
                    "color": "#31e3bd",
                    "thickness": 0.24
                },
                "bgcolor": "rgba(0,0,0,0)",
                "borderwidth": 0,
                "steps": [
                    {
                        "range": [0, 100],
                        "color": "rgba(45,76,84,0.38)"
                    }
                ]
            }
        ))

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#eafffa",
            height=280,
            margin=dict(l=25, r=25, t=55, b=15)
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with detail_col:

        st.markdown("""
        <div class="panel-heading">Classification Details</div>
        <div class="panel-subtitle">
            Summary of the model output
        </div>
        <div class="glass-panel">
            <div class="model-info-label">IDENTIFIED FOOD</div>
        """, unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="model-info-value"
                 style="font-size:19px;font-weight:800;">
                {prediction["food_type"]}
            </div>
            <br>
            <div class="model-info-label">FRESHNESS CLASS</div>
            <div style="color:{status_color};font-size:17px;font-weight:800;">
                {freshness}
            </div>
            <br>
            <div class="model-info-label">PREDICTED CLASS CONFIDENCE</div>
            <div class="model-info-value"
                 style="font-size:19px;font-weight:800;">
                {confidence:.2f}%
            </div>
        </div>
        """,
            unsafe_allow_html=True
        )

    st.caption(
        "Confidence represents the model's predicted class probability. "
        "It is not a calibrated measure of food safety."
    )

    st.write("")

    if st.button("↻  Clear Analysis Results"):
        st.session_state.pop("agrifreshnet_result", None)
        st.rerun()


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center;padding:12px 0 5px;">
    <div style="color:#45dcbf;font-size:10px;font-weight:800;
    letter-spacing:2px;">
        FRESHGUARD AI
    </div>
    <div style="color:#718e96;font-size:10px;margin-top:6px;">
        Independent vision-based freshness assessment · AgriFreshNET
    </div>
</div>
""", unsafe_allow_html=True)


