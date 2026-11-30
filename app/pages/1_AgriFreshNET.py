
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

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at 8% 0%, rgba(0, 190, 150, 0.13), transparent 34%),
        radial-gradient(ellipse at 95% 18%, rgba(0, 150, 220, 0.12), transparent 32%),
        #07111c;
    color: #edf8f7;
}

/* Main content spacing */
.block-container {
    padding-top: 2.2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Typography */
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

/* Eyebrow labels */
.page-eyebrow {
    color: #20e6c1;
    letter-spacing: 3px;
    font-size: 10px;
    font-weight: 800;
    text-transform: uppercase;
    margin-bottom: 10px;
}

/* Hero */
.hero-card {
    position: relative;
    overflow: hidden;
    padding: 30px 34px;
    border-radius: 24px;
    background:
        linear-gradient(115deg, rgba(15, 48, 53, 0.90), rgba(12, 30, 48, 0.88));
    border: 1px solid rgba(74, 208, 188, 0.23);
    box-shadow: 0 16px 45px rgba(0, 0, 0, 0.20);
    margin-bottom: 25px;
}

.hero-card:after {
    content: "◈";
    position: absolute;
    right: 38px;
    top: 10px;
    font-size: 145px;
    color: rgba(33, 224, 192, 0.055);
    pointer-events: none;
}

.hero-title {
    font-size: clamp(30px, 4vw, 43px);
    line-height: 1.1;
    font-weight: 800;
    color: #f3fffd;
    letter-spacing: -1.8px;
    margin: 8px 0 12px;
}

.hero-title span {
    background: linear-gradient(90deg, #36f0c5, #53cfff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    font-size: 14px;
    color: #b1c9ca;
    max-width: 650px;
    line-height: 1.8;
}

.engine-status {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 7px 12px;
    border-radius: 30px;
    background: rgba(0, 224, 177, 0.09);
    border: 1px solid rgba(0, 224, 177, 0.22);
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
}

/* Glass panels */
.glass-panel {
    background: linear-gradient(
        145deg,
        rgba(25, 52, 62, 0.75),
        rgba(13, 31, 45, 0.78)
    );
    border: 1px solid rgba(115, 190, 194, 0.17);
    border-radius: 20px;
    padding: 23px;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.13);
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

/* Upload area */
[data-testid="stFileUploader"] {
    background: rgba(6, 21, 32, 0.72);
    border: 1px dashed rgba(49, 210, 188, 0.35);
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
    background: rgba(11, 35, 43, 0.65);
    border: 1px dashed rgba(49, 210, 188, 0.28);
}

/* Uploaded image */
[data-testid="stImage"] img {
    border-radius: 15px;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(100deg, #10c99d, #24c7d6);
    color: #061820;
    border: none;
    border-radius: 12px;
    padding: 0.65rem 1rem;
    font-weight: 800;
    letter-spacing: 0.2px;
    transition: all 0.25s ease;
}

div.stButton > button:hover {
    background: linear-gradient(100deg, #32edbc, #50d9ed);
    color: #04151c;
    box-shadow: 0 0 22px rgba(35, 224, 195, 0.25);
    transform: translateY(-2px);
}

div.stButton > button:disabled {
    background: #24383e;
    color: #728b8f;
    border: 1px solid #314b50;
}

/* Result cards */
.result-card {
    height: 100%;
    min-height: 132px;
    padding: 20px;
    border-radius: 17px;
    background: linear-gradient(
        145deg,
        rgba(25, 58, 66, 0.80),
        rgba(13, 32, 47, 0.83)
    );
    border: 1px solid rgba(95, 190, 186, 0.20);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.12);
}

.result-label {
    color: #91afb3;
    font-size: 10px;
    letter-spacing: 1.8px;
    text-transform: uppercase;
    font-weight: 750;
}

.result-value {
    color: #46e9c4;
    font-size: 25px;
    font-weight: 800;
    margin-top: 17px;
    overflow-wrap: anywhere;
}

.result-value-small {
    font-size: 20px;
}

/* Result heading */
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

/* Info notice */
.notice-card {
    padding: 15px 18px;
    border-radius: 13px;
    background: rgba(20, 153, 133, 0.09);
    border: 1px solid rgba(41, 218, 182, 0.20);
    color: #b7d9d5;
    font-size: 13px;
    line-height: 1.7;
}

/* Model information */
.model-info {
    padding: 16px;
    border-radius: 14px;
    background: rgba(5, 22, 33, 0.55);
    border: 1px solid rgba(91, 167, 177, 0.14);
    margin-top: 17px;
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

/* Divider */
hr {
    border-color: rgba(125, 180, 185, 0.16) !important;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* Plotly chart */
.js-plotly-plot {
    border-radius: 16px;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    color: #819da3;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #091722;
}

/* Responsive */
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
    <div class="page-eyebrow">FRESHGUARD AI / VISION INTELLIGENCE ENGINE 01</div>
    <div class="engine-status">
        <span class="status-dot"></span>
        AGRIFRESHNET ENGINE
    </div>
    <div class="hero-title">
        See the freshness.<br>
        <span>Understand the quality.</span>
    </div>
    <div class="hero-description">
        Analyse food images using a 24-class convolutional neural network.
        Identify the food category and estimate its freshness stage
        through visual intelligence.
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
            <b style="color:{status_color};">{status_symbol} &nbsp; CLASSIFICATION RESULT</b><br>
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
                        "color": "rgba(45, 76, 84, 0.38)"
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
        """, unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="model-info-label">IDENTIFIED FOOD</div>
            <div class="model-info-value" style="font-size:19px;font-weight:800;">
                {prediction["food_type"]}
            </div>
            <br>
            <div class="model-info-label">FRESHNESS CLASS</div>
            <div style="color:{status_color};font-size:17px;font-weight:800;">
                {freshness}
            </div>
            <br>
            <div class="model-info-label">PREDICTED CLASS CONFIDENCE</div>
            <div class="model-info-value" style="font-size:19px;font-weight:800;">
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

