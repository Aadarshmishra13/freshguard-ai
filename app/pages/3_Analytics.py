
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Analytics | FreshGuard AI",
    page_icon="📊",
    layout="wide"
)

# ==================================================
# GLOBAL THEME
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 10%, rgba(0,180,190,.12), transparent 35%),
        radial-gradient(ellipse at 85% 35%, rgba(65,95,220,.10), transparent 35%),
        linear-gradient(135deg,#06111f,#0a1b2b 55%,#071321);
    color: #e8f7ff;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

h1,h2,h3,h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #eafaff !important;
}

p, label, .stMarkdown {
    color: #b9d0df;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg,rgba(18,48,68,.85),rgba(9,27,44,.85));
    border: 1px solid rgba(66,207,220,.22);
    border-radius: 15px;
    padding: 13px 16px;
    transition: .25s ease;
}

[data-testid="stMetric"]:hover {
    border-color: rgba(69,238,224,.65);
    box-shadow: 0 0 22px rgba(0,220,210,.13);
    transform: translateY(-3px);
}

[data-testid="stMetricValue"] {
    color: #65e8dd;
    font-family: 'Space Grotesk', sans-serif;
}

[data-testid="stMetricLabel"] {
    color: #a8c5d5;
}

[data-testid="stTabs"] button {
    color: #a8c7d8;
}

[data-testid="stTabs"] button[aria-selected="true"] {
    color: #5ce7dc;
}

div[data-testid="stPlotlyChart"] {
    background: rgba(9,27,44,.55);
    border: 1px solid rgba(75,190,210,.16);
    border-radius: 16px;
    padding: 8px;
}

hr {
    border-color: rgba(95,180,200,.16);
}

.stCaption {
    color: #7899ad;
}

.insight-panel {
    background: linear-gradient(145deg,rgba(15,43,61,.85),rgba(8,24,40,.9));
    border: 1px solid rgba(69,195,213,.2);
    border-radius: 16px;
    padding: 17px;
    margin-bottom: 10px;
}

.small-label {
    color: #72dcd8;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
    text-transform: uppercase;
}

div.stButton > button {
    border: 1px solid rgba(70,220,210,.3);
    background: rgba(12,45,61,.75);
    color: #dffcff;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# HOLOGRAPHIC TRACK
# ==================================================

st.html("""
<style>
.track-shell {
    position: relative;
    overflow: hidden;
    padding: 26px 24px 22px;
    border: 1px solid rgba(65,205,220,.24);
    border-radius: 23px;
    background:
        radial-gradient(ellipse at 50% 0%,rgba(0,210,210,.12),transparent 55%),
        linear-gradient(145deg,rgba(12,35,55,.94),rgba(5,19,34,.96));
    box-shadow: 0 15px 55px rgba(0,0,0,.24), inset 0 0 35px rgba(0,180,200,.035);
}

.track-heading {
    display:flex;
    justify-content:space-between;
    align-items:center;
    gap:12px;
    margin-bottom:24px;
}

.track-title {
    color:#eaffff;
    font-family:'Space Grotesk',sans-serif;
    font-size:19px;
    font-weight:700;
}

.track-status {
    color:#63e9d7;
    font-size:10px;
    letter-spacing:2px;
    border:1px solid rgba(75,230,205,.3);
    background:rgba(32,190,160,.08);
    padding:7px 11px;
    border-radius:30px;
}

.track-grid {
    position:relative;
    display:grid;
    grid-template-columns:repeat(5,minmax(0,1fr));
    gap:12px;
}

.track-grid:before {
    content:"";
    position:absolute;
    top:83px;
    left:9%;
    right:9%;
    height:2px;
    background:linear-gradient(90deg,#39e3ce,#44b9ff,#8d79ff,#45e1d1);
    box-shadow:0 0 12px rgba(49,220,220,.65);
    opacity:.75;
}

.track-node {
    position:relative;
    z-index:1;
    text-align:center;
    min-width:0;
    padding:8px 5px 12px;
    border-radius:17px;
    transition:.3s ease;
}

.track-node:hover {
    background:rgba(48,145,170,.09);
    transform:translateY(-5px);
}

.track-number {
    color:#6b9fb4;
    font-size:10px;
    letter-spacing:2px;
    margin-bottom:8px;
}

.holo {
    width:112px;
    height:112px;
    margin:0 auto 13px;
    position:relative;
    display:flex;
    align-items:center;
    justify-content:center;
    border-radius:50%;
    background:radial-gradient(circle,rgba(45,208,215,.14),rgba(17,70,100,.04) 55%,transparent 70%);
    filter:drop-shadow(0 0 13px rgba(55,220,220,.2));
}

.holo:before,.holo:after {
    content:"";
    position:absolute;
    border:1px solid rgba(76,226,224,.52);
    border-radius:50%;
    inset:8px;
    animation:orbit 9s linear infinite;
}

.holo:after {
    inset:17px;
    border-color:rgba(104,155,255,.45);
    transform:rotateX(65deg);
    animation:orbitReverse 7s linear infinite;
}

.holo-core {
    position:relative;
    z-index:2;
    font-size:43px;
    text-shadow:0 0 18px rgba(83,239,231,.7);
    animation:floatCore 3s ease-in-out infinite;
}

.holo-ring {
    position:absolute;
    inset:0;
    border:1px dashed rgba(85,203,245,.35);
    border-radius:50%;
    animation:orbit 16s linear infinite;
}

.holo-scan {
    position:absolute;
    z-index:3;
    left:12%;
    right:12%;
    height:2px;
    top:50%;
    background:#62fff1;
    box-shadow:0 0 10px #52f9ed;
    animation:scan 2.8s ease-in-out infinite;
}

.holo-dots {
    position:absolute;
    width:7px;
    height:7px;
    border-radius:50%;
    background:#76fff0;
    box-shadow:0 0 12px #76fff0;
    top:10px;
    right:19px;
}

.node-name {
    color:#e7faff;
    font-family:'Space Grotesk',sans-serif;
    font-weight:700;
    font-size:13px;
    line-height:1.4;
}

.node-sub {
    color:#87aabd;
    font-size:10px;
    margin-top:5px;
    line-height:1.5;
}

.track-footer {
    margin-top:22px;
    padding-top:13px;
    border-top:1px solid rgba(80,180,200,.16);
    display:flex;
    justify-content:space-between;
    gap:10px;
    flex-wrap:wrap;
    color:#7899ad;
    font-size:10px;
    letter-spacing:1px;
}

@keyframes orbit {
    from { transform:rotate(0deg); }
    to { transform:rotate(360deg); }
}
@keyframes orbitReverse {
    from { transform:rotate(360deg) rotateX(65deg); }
    to { transform:rotate(0deg) rotateX(65deg); }
}
@keyframes floatCore {
    0%,100% { transform:translateY(0); }
    50% { transform:translateY(-7px); }
}
@keyframes scan {
    0%,100% { transform:translateY(-25px); opacity:.25; }
    50% { transform:translateY(25px); opacity:1; }
}

@media(max-width:850px) {
    .track-grid {
        grid-template-columns:repeat(2,minmax(0,1fr));
    }
    .track-grid:before { display:none; }
    .track-node:last-child {
        grid-column:1 / -1;
    }
}
@media(max-width:480px) {
    .track-grid { grid-template-columns:1fr 1fr; }
    .holo { width:88px;height:88px; }
    .holo-core { font-size:34px; }
    .track-title { font-size:16px; }
}
</style>

<div class="track-shell">
    <div class="track-heading">
        <div>
            <div style="color:#65dcd9;font-size:10px;letter-spacing:3px;font-weight:700;">
                FRESHGUARD AI / SYSTEM MAP
            </div>
            <div class="track-title">The Intelligence Track</div>
        </div>
        <div class="track-status">● SYSTEM ONLINE</div>
    </div>

    <div class="track-grid">

        <div class="track-node">
            <div class="track-number">01 / CORE</div>
            <div class="holo">
                <div class="holo-ring"></div>
                <div class="holo-core">🌐</div>
                <div class="holo-dots"></div>
            </div>
            <div class="node-name">Command Core</div>
            <div class="node-sub">Platform overview<br>02 intelligence systems</div>
        </div>

        <div class="track-node">
            <div class="track-number">02 / VISION</div>
            <div class="holo">
                <div class="holo-ring"></div>
                <div class="holo-core">🍎</div>
                <div class="holo-scan"></div>
            </div>
            <div class="node-name">Vision Intelligence</div>
            <div class="node-sub">AgriFreshNET<br>24-class food vision</div>
        </div>

        <div class="track-node">
            <div class="track-number">03 / STORAGE</div>
            <div class="holo">
                <div class="holo-ring"></div>
                <div class="holo-core">🧊</div>
                <div class="holo-dots"></div>
            </div>
            <div class="node-name">Storage Intelligence</div>
            <div class="node-sub">IntelliStore<br>Environmental prediction</div>
        </div>

        <div class="track-node">
            <div class="track-number">04 / INSIGHTS</div>
            <div class="holo">
                <div class="holo-ring"></div>
                <div class="holo-core">🧬</div>
                <div class="holo-dots"></div>
            </div>
            <div class="node-name">Predictive Insights</div>
            <div class="node-sub">Feature importance<br>Model interpretation</div>
        </div>

        <div class="track-node">
            <div class="track-number">05 / VALIDATION</div>
            <div class="holo">
                <div class="holo-ring"></div>
                <div class="holo-core">🛡️</div>
                <div class="holo-dots"></div>
            </div>
            <div class="node-name">Validation Zone</div>
            <div class="node-sub">Research limitations<br>Future validation</div>
        </div>

    </div>

    <div class="track-footer">
        <span>VISION ANALYSIS</span>
        <span>ENVIRONMENTAL ANALYSIS</span>
        <span>PREDICTIVE INTERPRETATION</span>
        <span>RESEARCH VALIDATION</span>
    </div>
</div>
""")

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)


# ==================================================
# PLATFORM OVERVIEW
# ==================================================

st.markdown("""
<div class="small-label">01 / Command Core</div>
""", unsafe_allow_html=True)

st.markdown("## Platform overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Independent models", "02")
c2.metric("Vision classes", "24")
c3.metric("Storage observations", "250")
c4.metric("Food categories", "10")

st.caption("Two independent prediction engines. Two different data sources.")


# ==================================================
# MODEL PERFORMANCE
# ==================================================

st.divider()

st.markdown("""
<div class="small-label">02 + 03 / Engine performance</div>
""", unsafe_allow_html=True)

st.markdown("## Performance comparison")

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
    range_y=[0, 110],
    color_discrete_map={
        "AgriFreshNET": "#43dfd0",
        "IntelliStore": "#718cff"
    },
    template="plotly_dark"
)

fig.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside",
    marker_line_width=0
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#c8e1ed", family="DM Sans"),
    legend_title="",
    yaxis_title="Score (%)",
    xaxis_title="",
    margin=dict(l=15,r=15,t=30,b=15),
    yaxis=dict(gridcolor="rgba(120,180,200,.12)", range=[0,110]),
    legend=dict(orientation="h", y=1.13, x=0)
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Held-out test results. Different datasets and test-set sizes; "
    "comparison is descriptive, not a direct benchmark."
)


# ==================================================
# INDIVIDUAL ENGINE EVALUATION
# ==================================================

st.divider()

st.markdown("""
<div class="small-label">Engine diagnostics / Detailed evaluation</div>
""", unsafe_allow_html=True)

tab1, tab2 = st.tabs([
    "🍎  AgriFreshNET",
    "🧊  IntelliStore"
])

with tab1:

    st.markdown("### Vision Intelligence")

    a1, a2, a3, a4 = st.columns(4)
    a1.metric("Accuracy", "87.34%")
    a2.metric("Macro precision", "87.04%")
    a3.metric("Macro recall", "86.77%")
    a4.metric("Macro F1", "86.66%")

    left, right = st.columns([1.1, 1])

    with left:
        st.markdown("#### Model diagnostics")
        st.markdown("""
        <div class="insight-panel">
            <div class="small-label">Architecture</div>
            <h3 style="margin:5px 0 12px;">Custom CNN</h3>
            <span style="color:#9db8ca;font-size:13px;">
                14,033 images &nbsp; · &nbsp; 24 classes
            </span>
            <hr style="border-color:rgba(100,190,210,.15);">
            <div style="display:flex;justify-content:space-between;">
                <span>Test samples</span><b>2,765</b>
            </div>
            <div style="display:flex;justify-content:space-between;margin-top:9px;">
                <span>Correct predictions</span><b style="color:#5ce2cb;">2,415</b>
            </div>
            <div style="display:flex;justify-content:space-between;margin-top:9px;">
                <span>Incorrect predictions</span><b style="color:#ff9d9d;">350</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("#### Freshness spectrum")

        stage_df = pd.DataFrame({
            "Stage": ["Fresh", "Nearing Spoilage", "Spoiled"],
            "Meaning": [
                "Fresh condition",
                "Intermediate condition",
                "Spoilage condition"
            ]
        })

        for _, row in stage_df.iterrows():
            st.markdown(
                f"""
                <div style="
                    background:rgba(13,42,59,.75);
                    border:1px solid rgba(75,195,210,.17);
                    border-radius:10px;
                    padding:11px 13px;
                    margin-bottom:8px;">
                    <b style="color:#e5fbff;">{row['Stage']}</b>
                    <div style="font-size:11px;color:#8eabba;margin-top:3px;">
                        {row['Meaning']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.caption("Image-based classification across 8 food types and 3 freshness stages.")


with tab2:

    st.markdown("### Environmental Intelligence")

    i1, i2, i3, i4 = st.columns(4)
    i1.metric("Accuracy", "85.42%")
    i2.metric("Precision", "85.71%")
    i3.metric("Recall", "81.82%")
    i4.metric("F1-score", "83.72%")

    left, right = st.columns([1.1, 1])

    with left:
        st.markdown("#### Model diagnostics")
        st.markdown("""
        <div class="insight-panel">
            <div class="small-label">Selected algorithm</div>
            <h3 style="margin:5px 0 12px;">Linear SVM</h3>
            <span style="color:#9db8ca;font-size:13px;">
                250 laboratory observations &nbsp; · &nbsp; 10 food categories
            </span>
            <hr style="border-color:rgba(100,190,210,.15);">
            <div style="display:flex;justify-content:space-between;">
                <span>Held-out test samples</span><b>48</b>
            </div>
            <div style="display:flex;justify-content:space-between;margin-top:9px;">
                <span>Correct predictions</span><b style="color:#5ce2cb;">41</b>
            </div>
            <div style="display:flex;justify-content:space-between;margin-top:9px;">
                <span>Incorrect predictions</span><b style="color:#ff9d9d;">7</b>
            </div>
            <hr style="border-color:rgba(100,190,210,.15);">
            <div style="display:flex;justify-content:space-between;">
                <span>Grouped CV ROC-AUC</span><b>0.9460 ± 0.0222</b>
            </div>
            <div style="display:flex;justify-content:space-between;margin-top:9px;">
                <span>Test ROC-AUC</span><b>0.9126</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("#### Environmental inputs")

        sensor_data = [
            ("🍏", "Fruit category"),
            ("🌡️", "Temperature"),
            ("💧", "Humidity"),
            ("☁️", "CO₂ concentration"),
            ("⏳", "Storage duration")
        ]

        for emoji, label in sensor_data:
            st.markdown(
                f"""
                <div style="
                    display:flex;align-items:center;gap:12px;
                    background:rgba(13,42,59,.75);
                    border:1px solid rgba(75,195,210,.17);
                    border-radius:10px;padding:9px 13px;margin-bottom:7px;">
                    <span style="font-size:19px;">{emoji}</span>
                    <span style="color:#d6eff7;font-size:13px;">{label}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.caption("Binary spoilage prediction from laboratory storage observations.")


# ==================================================
# PREDICTIVE INSIGHTS
# ==================================================

st.divider()

st.markdown("""
<div class="small-label">04 / Predictive insights</div>
""", unsafe_allow_html=True)

st.markdown("## IntelliStore feature importance")

st.caption("Which inputs contributed most to predictive performance?")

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
}).sort_values("Importance", ascending=True)

fig2 = px.bar(
    importance_df,
    x="Importance",
    y="Feature",
    orientation="h",
    text="Importance",
    color="Importance",
    color_continuous_scale=[
        "#526dff", "#39c9d4", "#63f0ce"
    ],
    template="plotly_dark"
)

fig2.update_traces(
    texttemplate="%{text:.4f}",
    textposition="outside"
)

fig2.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#c8e1ed", family="DM Sans"),
    coloraxis_showscale=False,
    xaxis_title="Permutation importance",
    yaxis_title="",
    margin=dict(l=15,r=35,t=15,b=15),
    xaxis=dict(gridcolor="rgba(120,180,200,.12)")
)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    "Days was the strongest measured contributor in this evaluation. "
    "Near-zero or negative importance does not establish lack of biological relevance."
)


# ==================================================
# DATASET SNAPSHOT
# ==================================================

st.divider()

st.markdown("""
<div class="small-label">Dataset intelligence / Data sources</div>
""", unsafe_allow_html=True)

st.markdown("## Dataset snapshot")

d1, d2 = st.columns(2)

with d1:
    st.markdown("""
    <div class="insight-panel" style="border-top:2px solid #45dfd0;">
        <div class="small-label">Vision dataset</div>
        <h3 style="margin:7px 0;">🍎 AgriFreshNET</h3>
        <div style="font-size:26px;font-weight:700;color:#63e8d9;">
            14,033
        </div>
        <div style="font-size:11px;color:#8faabd;">PROCESSED IMAGES</div>
        <hr style="border-color:rgba(100,190,210,.15);">
        <div style="display:flex;justify-content:space-between;">
            <span>Food types</span><b>8</b>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:8px;">
            <span>Freshness stages</span><b>3</b>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:8px;">
            <span>Classification classes</span><b>24</b>
        </div>
        <div style="margin-top:12px;color:#6edbd4;font-size:11px;">
            IMAGE-BASED PREDICTION
        </div>
    </div>
    """, unsafe_allow_html=True)

with d2:
    st.markdown("""
    <div class="insight-panel" style="border-top:2px solid #7e9aff;">
        <div class="small-label">Environmental dataset</div>
        <h3 style="margin:7px 0;">🧊 IntelliStore</h3>
        <div style="font-size:26px;font-weight:700;color:#91a8ff;">
            250
        </div>
        <div style="font-size:11px;color:#8faabd;">LABORATORY OBSERVATIONS</div>
        <hr style="border-color:rgba(100,190,210,.15);">
        <div style="display:flex;justify-content:space-between;">
            <span>Food categories</span><b>10</b>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:8px;">
            <span>Input variables</span><b>5</b>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:8px;">
            <span>Prediction classes</span><b>2</b>
        </div>
        <div style="margin-top:12px;color:#91a8ff;font-size:11px;">
            ENVIRONMENTAL DATA PREDICTION
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# VALIDATION ZONE
# ==================================================

st.divider()

st.markdown("""
<div class="small-label">05 / Validation zone</div>
""", unsafe_allow_html=True)

st.markdown("## Research readiness")

with st.expander("Explore research considerations", expanded=False):

    considerations = [
        (
            "01",
            "Dataset generalisation",
            "IntelliStore uses a relatively small laboratory-based dataset. "
            "Validation on larger and more diverse real-world storage observations is required."
        ),
        (
            "02",
            "Independent model architecture",
            "AgriFreshNET and IntelliStore generate separate predictions using different data sources. "
            "The current platform does not perform multimodal data fusion."
        ),
        (
            "03",
            "Prediction interpretation",
            "Model confidence and spoilage probability are computational estimates, "
            "not guarantees of food safety."
        ),
        (
            "04",
            "Further validation",
            "Additional external testing, larger datasets and real-world sensor observations "
            "are needed before broader deployment."
        )
    ]

    for number, heading, description in considerations:
        st.markdown(f"""
        <div class="insight-panel">
            <div style="display:flex;gap:13px;align-items:flex-start;">
                <div style="
                    color:#63e8d9;font-family:'Space Grotesk';
                    font-size:19px;font-weight:700;">{number}</div>
                <div>
                    <b style="color:#e6faff;">{heading}</b>
                    <div style="font-size:12px;color:#9cb6c7;margin-top:5px;">
                        {description}
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# FOOTER
# ==================================================

st.html("""
<div style="
    text-align:center;
    padding:22px 0 8px;
    border-top:1px solid rgba(90,180,200,.15);
    margin-top:18px;">
    <div style="
        color:#70dcd8;
        font-size:10px;
        font-weight:700;
        letter-spacing:3px;">
        FRESHGUARD AI
    </div>
    <div style="color:#7896aa;font-size:11px;margin-top:6px;">
        Independent Food Freshness & Spoilage Intelligence
    </div>
</div>
""")


