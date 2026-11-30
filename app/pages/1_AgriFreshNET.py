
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

# ---------------- PAGE STYLING ----------------

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #07352e 0%, transparent 35%),
        radial-gradient(ellipse at 95% 25%, #062b3c 0%, transparent 32%),
        #071111;
    color: #eafffa;
}

h1, h2, h3 {
    color: #eafffa !important;
}

.page-eyebrow {
    color: #00e6c3;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: 700;
}

.upload-panel {
    background: linear-gradient(145deg, #102522, #0b191e);
    border: 1px solid #1c5148;
    border-radius: 18px;
    padding: 24px;
}

.result-panel {
    background: linear-gradient(145deg, #102522, #0b191e);
    border: 1px solid #17665a;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
}

.result-label {
    color: #91aaa5;
    font-size: 12px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.result-value {
    color: #00e6c3;
    font-size: 30px;
    font-weight: 700;
    margin: 12px 0;
}

div.stButton > button {
    background: linear-gradient(90deg, #00b98b, #00cfc1);
    color: #041512;
    border: none;
    border-radius: 10px;
    font-weight: 700;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #00d6a2, #36dfff);
    color: #041512;
    box-shadow: 0 0 20px rgba(0,230,195,0.25);
}

[data-testid="stFileUploader"] {
    background: #0c1c1b;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="page-eyebrow">VISION INTELLIGENCE ENGINE / 01</div>',
    unsafe_allow_html=True
)

st.title("AgriFreshNET")
st.markdown(
    "### AI-powered food freshness assessment"
)

st.markdown(
    "Upload a food image to analyse its visual characteristics "
    "and estimate its freshness stage."
)

st.divider()


# ---------------- IMAGE UPLOAD ----------------

left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown("### Image Input")

    uploaded_file = st.file_uploader(
        "Upload a food image",
        type=["jpg", "jpeg", "png", "webp"],
        help="Upload a clear image of one food item."
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded food image",
            use_container_width=True
        )

    else:
        st.markdown("""
        <div class="upload-panel">
            <h3 style="color:#00e6c3;">◈ Visual Analysis</h3>
            <p style="color:#a8c0bb;">
                Upload an image to begin the freshness assessment.
            </p>
            <p style="color:#64847c;font-size:12px;">
                Supported formats: JPG, JPEG, PNG, WEBP
            </p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- PREDICTION ----------------

with right:
    st.markdown("### Prediction Engine")

    st.markdown("""
    <div class="upload-panel">
        <p style="color:#00e6c3;font-weight:700;">
            AGRIFRESHNET / CUSTOM CNN
        </p>
        <p style="color:#a8c0bb;">
            24-class classification architecture
        </p>
        <p style="color:#a8c0bb;">
            Input resolution: 224 × 224
        </p>
        <p style="color:#a8c0bb;">
            Output: Food category + freshness stage
        </p>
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
                    "Analysing visual characteristics..."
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

    st.markdown(
        '<div class="page-eyebrow">ANALYSIS COMPLETE / RESULTS</div>',
        unsafe_allow_html=True
    )

    st.header("Freshness Assessment")

    freshness = prediction["freshness_stage"]

    if freshness == "Fresh":
        status_color = "#00e6a0"
        status_message = "The model classified this sample as Fresh."

    elif freshness == "Nearing Spoilage":
        status_color = "#e5c65a"
        status_message = "The model classified this sample as Nearing Spoilage."

    else:
        status_color = "#ff657a"
        status_message = "The model classified this sample as Spoiled."

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="result-panel">
                <div class="result-label">Food Category</div>
                <div class="result-value">{prediction["food_type"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="result-panel">
                <div class="result-label">Freshness Status</div>
                <div style="color:{status_color};font-size:24px;
                font-weight:700;margin:12px 0;">
                    {freshness}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="result-panel">
                <div class="result-label">Prediction Confidence</div>
                <div class="result-value">
                    {prediction["confidence"]:.2f}%
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")
    st.info(status_message)

    confidence = prediction["confidence"]

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=confidence,
        number={"suffix": "%", "font": {"color": "#eafffa"}},
        title={"text": "Model Confidence", "font": {"color": "#91aaa5"}},
        gauge={
            "axis": {
                "range": [0, 100],
                "tickcolor": "#91aaa5"
            },
            "bar": {"color": "#00e6c3"},
            "bgcolor": "#102321",
            "bordercolor": "#17665a",
            "steps": [
                {"range": [0, 100], "color": "#102321"}
            ]
        }
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#eafffa",
        height=260,
        margin=dict(l=30, r=30, t=55, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Confidence represents the model's predicted class probability. "
        "It is not a calibrated measure of food safety."
    )

    if st.button("Clear Results"):
        st.session_state.pop("agrifreshnet_result", None)
        st.rerun()

