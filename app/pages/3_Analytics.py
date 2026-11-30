
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Analytics | FreshGuard AI",
    page_icon="📊",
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
p, label {
    color: #c2d9df;
}
div[data-testid="stMetric"] {
    background: rgba(15, 49, 61, 0.65);
    border: 1px solid rgba(0, 220, 190, 0.25);
    padding: 16px;
    border-radius: 14px;
}
.insight-card {
    background: rgba(12, 39, 52, 0.75);
    border: 1px solid rgba(0, 220, 190, 0.2);
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 📊 FreshGuard AI Analytics")
st.markdown(
    "### Model Performance, Evaluation and Predictive Insights"
)
st.markdown(
    "An analytical overview of the two independent intelligence systems "
    "within FreshGuard AI."
)

st.divider()

# --------------------------------------------------
# MODEL PERFORMANCE DATA
# --------------------------------------------------

agrifresh = {
    "Accuracy": 87.34,
    "Precision": 87.04,
    "Recall": 86.77,
    "F1-score": 86.66
}

intellistore = {
    "Accuracy": 85.42,
    "Precision": 85.71,
    "Recall": 81.82,
    "F1-score": 83.72
}

# --------------------------------------------------
# OVERVIEW METRICS
# --------------------------------------------------

st.markdown("## Platform overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Independent models", "02")

with c2:
    st.metric("AgriFreshNET classes", "24")

with c3:
    st.metric("IntelliStore observations", "250")

with c4:
    st.metric("Food categories", "10")

st.divider()

# --------------------------------------------------
# PERFORMANCE COMPARISON
# --------------------------------------------------

st.markdown("## Model performance comparison")

st.caption(
    "The following values are held-out test results. "
    "The models were evaluated on different datasets and test-set sizes, "
    "so this comparison is descriptive rather than a direct benchmark."
)

performance_df = pd.DataFrame({
    "Metric": [
        "Accuracy", "Precision", "Recall", "F1-score",
        "Accuracy", "Precision", "Recall", "F1-score"
    ],
    "Score": [
        agrifresh["Accuracy"],
        agrifresh["Precision"],
        agrifresh["Recall"],
        agrifresh["F1-score"],
        intellistore["Accuracy"],
        intellistore["Precision"],
        intellistore["Recall"],
        intellistore["F1-score"]
    ],
    "Model": [
        "AgriFreshNET", "AgriFreshNET",
        "AgriFreshNET", "AgriFreshNET",
        "IntelliStore", "IntelliStore",
        "IntelliStore", "IntelliStore"
    ]
})

fig = px.bar(
    performance_df,
    x="Metric",
    y="Score",
    color="Model",
    barmode="group",
    text="Score",
    range_y=[0, 105],
    template="plotly_dark"
)

fig.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    legend_title="Model",
    yaxis_title="Performance (%)",
    xaxis_title="Evaluation metric"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# MODEL-SPECIFIC PERFORMANCE
# --------------------------------------------------

st.divider()
st.markdown("## Individual model evaluation")

tab1, tab2 = st.tabs(["AgriFreshNET", "IntelliStore"])

with tab1:
    st.markdown("### AgriFreshNET — Vision Intelligence")

    a1, a2, a3, a4 = st.columns(4)

    a1.metric("Accuracy", "87.34%")
    a2.metric("Macro Precision", "87.04%")
    a3.metric("Macro Recall", "86.77%")
    a4.metric("Macro F1-score", "86.66%")

    st.markdown("#### Evaluation details")

    st.markdown("""
    <div class="insight-card">
        <b>Architecture:</b> Custom Convolutional Neural Network (CNN)<br><br>
        <b>Classification:</b> 24 classes<br><br>
        <b>Dataset:</b> 14,033 images<br><br>
        <b>Test samples:</b> 2,765<br><br>
        <b>Correct predictions:</b> 2,415<br><br>
        <b>Incorrect predictions:</b> 350
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### Freshness classification")

    stage_df = pd.DataFrame({
        "Freshness stage": [
            "Fresh",
            "Nearing Spoilage",
            "Spoiled"
        ],
        "Description": [
            "Fresh food condition",
            "Intermediate freshness condition",
            "Spoilage condition"
        ]
    })

    st.dataframe(
        stage_df,
        hide_index=True,
        use_container_width=True
    )

    st.info(
        "AgriFreshNET uses image-based classification across "
        "8 food types and 3 freshness stages."
    )

with tab2:
    st.markdown("### IntelliStore — Environmental Intelligence")

    i1, i2, i3, i4 = st.columns(4)

    i1.metric("Accuracy", "85.42%")
    i2.metric("Precision", "85.71%")
    i3.metric("Recall", "81.82%")
    i4.metric("F1-score", "83.72%")

    st.markdown("#### Evaluation details")

    st.markdown("""
    <div class="insight-card">
        <b>Selected algorithm:</b> Linear Support Vector Machine (SVM)<br><br>
        <b>Dataset:</b> 250 laboratory observations<br><br>
        <b>Food categories:</b> 10<br><br>
        <b>Held-out test samples:</b> 48<br><br>
        <b>Correct predictions:</b> 41<br><br>
        <b>Incorrect predictions:</b> 7<br><br>
        <b>Grouped 5-fold CV ROC-AUC:</b> 0.9460 ± 0.0222<br><br>
        <b>Held-out test ROC-AUC:</b> 0.9126
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "IntelliStore estimates spoilage using fruit type, "
        "temperature, humidity, CO₂ concentration and storage duration."
    )

# --------------------------------------------------
# FEATURE IMPORTANCE
# --------------------------------------------------

st.divider()
st.markdown("## IntelliStore — Feature importance")

st.markdown(
    "Permutation feature importance measured the reduction in "
    "model performance when each input feature was shuffled."
)

importance_df = pd.DataFrame({
    "Feature": [
        "Days",
        "Fruit",
        "Temperature",
        "Humidity",
        "CO₂"
    ],
    "Importance": [
        0.420134,
        0.290385,
        0.224592,
        0.023601,
        -0.002681
    ]
})

importance_df = importance_df.sort_values(
    "Importance",
    ascending=True
)

fig2 = px.bar(
    importance_df,
    x="Importance",
    y="Feature",
    orientation="h",
    text="Importance",
    template="plotly_dark"
)

fig2.update_traces(
    texttemplate="%{text:.4f}",
    textposition="outside"
)

fig2.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    xaxis_title="Permutation importance",
    yaxis_title="Input feature"
)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    "Negative or near-zero importance does not establish that a feature "
    "has no biological relevance. These values describe its measured "
    "predictive contribution in this particular evaluation."
)

# --------------------------------------------------
# DATASET OVERVIEW
# --------------------------------------------------

st.divider()
st.markdown("## Dataset overview")

d1, d2 = st.columns(2)

with d1:
    st.markdown("### AgriFreshNET")
    st.markdown("""
    - 14,033 processed images
    - 8 food categories
    - 3 freshness stages
    - 24 classification classes
    - Image-based prediction
    """)

with d2:
    st.markdown("### IntelliStore")
    st.markdown("""
    - 250 laboratory observations
    - 10 food categories
    - 5 input variables
    - Binary spoilage classification
    - Environmental data-based prediction
    """)

# --------------------------------------------------
# LIMITATIONS AND INTERPRETATION
# --------------------------------------------------

st.divider()
st.markdown("## Research considerations")

st.markdown("""
<div class="insight-card">
    <h4>01 — Dataset generalisation</h4>
    IntelliStore uses a relatively small laboratory-based dataset.
    Its performance requires validation on larger and more diverse
    real-world storage observations.
</div>

<div class="insight-card">
    <h4>02 — Independent model architecture</h4>
    AgriFreshNET and IntelliStore generate separate predictions
    using different data sources. The current platform does not
    perform multimodal data fusion.
</div>

<div class="insight-card">
    <h4>03 — Prediction interpretation</h4>
    Model confidence and spoilage probability are computational
    estimates, not guarantees of food safety.
</div>

<div class="insight-card">
    <h4>04 — Further validation</h4>
    Additional external testing, larger datasets and real-world
    sensor observations are needed before broader deployment.
</div>
""", unsafe_allow_html=True)

st.divider()

st.caption(
    "FreshGuard AI | Analytics Dashboard | "
    "Independent Food Freshness and Spoilage Intelligence"
)

