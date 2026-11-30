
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

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071522 0%, #0b202d 55%, #071522 100%);
    color: #e8f5f5;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3 {
    color: #e8ffff !important;
}
p, label, .stMarkdown {
    color: #c2d9df;
}
div[data-testid="stMetric"] {
    background: rgba(15, 49, 61, 0.65);
    border: 1px solid rgba(0, 220, 190, 0.25);
    padding: 18px;
    border-radius: 14px;
}
div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #00bfa6, #00d4c8);
    color: #061820;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 0.65rem 1.4rem;
}
div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #65f0dc;
    color: #061820;
}
.info-card {
    background: rgba(12, 39, 52, 0.75);
    border: 1px solid rgba(0, 220, 190, 0.2);
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 15px;
}
.result-card {
    background: rgba(0, 191, 166, 0.10);
    border: 1px solid rgba(0, 220, 190, 0.4);
    border-radius: 16px;
    padding: 24px;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 🌡️ IntelliStore")
st.markdown(
    "### Environmental Intelligence for Perishable Food Storage"
)
st.markdown(
    "Estimate spoilage risk using storage conditions and food-specific information."
)

st.divider()

left, right = st.columns([1.5, 1])

with left:
    st.markdown("## Enter storage conditions")

    fruit_types = [
        "Apple", "Banana", "Grapes", "Jackfruit", "Lemon",
        "Litchi", "Mango", "Papaya", "Plum", "Tomato"
    ]

    with st.form("intellistore_form"):
        fruit = st.selectbox("Food type", fruit_types)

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
            "Analyse Storage Conditions",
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
    st.markdown("## About the model")
    st.markdown("""
    <div class="info-card">
        <h3>IntelliStore</h3>
        <p><b>Algorithm:</b> Linear Support Vector Machine (SVM)</p>
        <p><b>Training dataset:</b> 250 observations</p>
        <p><b>Food categories:</b> 10</p>
        <p><b>Input variables:</b> 5</p>
        <p><b>Held-out test accuracy:</b> 85.42%</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "The model was developed using a small, laboratory-based dataset. "
        "Its results require further validation on larger and real-world datasets."
    )

if "intellistore_result" in st.session_state:
    result = st.session_state["intellistore_result"]
    inputs = st.session_state["intellistore_inputs"]

    st.divider()
    st.markdown("## Analysis result")

    st.markdown(
        f"""
        <div class="result-card">
            <h2>{result['prediction']}</h2>
            <p>IntelliStore's predicted storage outcome for the supplied conditions.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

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

    st.markdown("### Submitted conditions")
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

st.divider()
st.caption(
    "FreshGuard AI | IntelliStore — Environmental Food Spoilage Prediction"
)

