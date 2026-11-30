
import streamlit as st

st.set_page_config(
    page_title="FreshGuard AI | Food Intelligence",
    page_icon="🥬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #071111;
    --panel: #0d1c1b;
    --panel2: #102321;
    --teal: #00e6c3;
    --cyan: #36dfff;
    --emerald: #00c98d;
    --muted: #91aaa5;
    --white: #eafffa;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #07352e 0%, transparent 35%),
        radial-gradient(ellipse at 95% 25%, #062b3c 0%, transparent 32%),
        var(--bg);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #091716;
    border-right: 1px solid #17443d;
}

[data-testid="stSidebar"] * {
    color: var(--white);
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--white) !important;
}

.hero {
    padding: 48px 35px 42px 35px;
    border: 1px solid #17665a;
    border-radius: 22px;
    background: linear-gradient(120deg, #102b27 0%, #0b1c25 60%, #102a35 100%);
    box-shadow: 0 0 45px rgba(0, 230, 195, 0.08);
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    width: 240px;
    height: 240px;
    right: -65px;
    top: -90px;
    border-radius: 50%;
    border: 1px solid rgba(0,230,195,0.22);
    box-shadow: 0 0 55px rgba(0,230,195,0.10);
}

.eyebrow {
    color: var(--teal);
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(36px, 5vw, 62px);
    line-height: 1.08;
    font-weight: 700;
    margin: 18px 0;
    color: #f0fffc;
}

.gradient-text {
    background: linear-gradient(90deg, #00e6c3, #36dfff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    max-width: 680px;
    color: #b1cbc5;
    font-size: 16px;
    line-height: 1.8;
}

.section-label {
    color: #00e6c3;
    letter-spacing: 2px;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.model-card {
    background: linear-gradient(145deg, #102522, #0b191e);
    border: 1px solid #1c5148;
    border-radius: 18px;
    padding: 25px;
    min-height: 235px;
    transition: all 0.25s ease;
}

.model-card:hover {
    border-color: #00e6c3;
    box-shadow: 0 0 28px rgba(0,230,195,0.12);
    transform: translateY(-3px);
}

.model-icon {
    font-size: 28px;
    margin-bottom: 15px;
}

.model-card h3 {
    margin: 5px 0 10px 0;
    font-size: 22px;
}

.model-card p {
    color: #a8c0bb;
    line-height: 1.7;
    font-size: 14px;
}

.tag {
    display: inline-block;
    color: #00e6c3;
    border: 1px solid #17665a;
    background: rgba(0,230,195,0.07);
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 10px;
    letter-spacing: 1px;
    margin-bottom: 10px;
}

.info-panel {
    background: #0c1c1b;
    border: 1px solid #183e38;
    border-radius: 16px;
    padding: 22px;
    min-height: 130px;
}

.info-panel p {
    color: #a8c0bb;
    font-size: 14px;
    line-height: 1.7;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid #21443e;
}

.stTabs [data-baseweb="tab"] {
    color: #9ab7af;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #00e6c3 !important;
}

div.stButton > button {
    background: linear-gradient(90deg, #00b98b, #00cfc1);
    color: #041512;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 10px 22px;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #00d6a2, #36dfff);
    color: #041512;
    box-shadow: 0 0 20px rgba(0,230,195,0.25);
}

.footer {
    text-align: center;
    color: #64847c;
    font-size: 12px;
    padding: 25px 0 10px 0;
    border-top: 1px solid #183a34;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 🥬 FRESHGUARD")
    st.markdown(
        "<span style='color:#00e6c3;letter-spacing:2px;"
        "font-size:10px;'>FOOD INTELLIGENCE SYSTEM</span>",
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### NAVIGATION")
    st.markdown("◈  Overview")
    st.markdown("◈  AgriFreshNET")
    st.markdown("◈  IntelliStore")
    st.markdown("◈  Analytics")

    st.divider()

    st.markdown(
        "<p style='color:#819c95;font-size:12px;'>"
        "Independent AI prediction engines<br>"
        "Vision + Environmental Intelligence"
        "</p>",
        unsafe_allow_html=True
    )


# ---------------- HERO ----------------

st.markdown("""
<div class="hero">
    <div class="eyebrow">NEXT-GENERATION FOOD INTELLIGENCE</div>
    <div class="hero-title">
        Understand freshness.<br>
        <span class="gradient-text">Predict spoilage.</span>
    </div>
    <div class="hero-description">
        An intelligent food quality assessment platform combining
        computer vision and environmental machine learning to
        deliver data-driven insights into food freshness and
        storage conditions.
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")


# ---------------- MODEL ENGINES ----------------

st.markdown('<div class="section-label">THE INTELLIGENCE ENGINES</div>',
            unsafe_allow_html=True)

st.header("Two models. One platform.")

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="model-card">
        <div class="model-icon">◈ 📷</div>
        <div class="tag">COMPUTER VISION</div>
        <h3>AgriFreshNET</h3>
        <p>
            Analyse food images using a deep learning vision model.
            Identify food categories and classify freshness into
            Fresh, Nearing Spoilage, or Spoiled.
        </p>
        <p style="color:#00e6c3;font-weight:600;">
            24 classification classes
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="model-card">
        <div class="model-icon">◈ 🌡️</div>
        <div class="tag">ENVIRONMENTAL INTELLIGENCE</div>
        <h3>IntelliStore</h3>
        <p>
            Evaluate environmental storage conditions through
            temperature, humidity, storage duration, and CO₂
            measurements to estimate spoilage risk.
        </p>
        <p style="color:#36dfff;font-weight:600;">
            4 environmental input features
        </p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()


# ---------------- INTERACTIVE INFORMATION ----------------

st.markdown('<div class="section-label">EXPLORE THE PLATFORM</div>',
            unsafe_allow_html=True)

st.header("Inside FreshGuard AI")

tab1, tab2, tab3 = st.tabs([
    "◈  Vision Intelligence",
    "◈  Storage Intelligence",
    "◈  Platform Architecture"
])

with tab1:
    st.subheader("AgriFreshNET")
    st.write(
        "The vision engine analyses visual characteristics of food "
        "and predicts one of three freshness stages."
    )

    a, b, c = st.columns(3)

    a.markdown('<div class="info-panel"><h3>01</h3><p>Fresh</p></div>',
               unsafe_allow_html=True)
    b.markdown('<div class="info-panel"><h3>02</h3><p>Nearing Spoilage</p></div>',
               unsafe_allow_html=True)
    c.markdown('<div class="info-panel"><h3>03</h3><p>Spoiled</p></div>',
               unsafe_allow_html=True)

with tab2:
    st.subheader("IntelliStore")
    st.write(
        "The environmental engine uses storage-related measurements "
        "to predict whether food is likely to be spoiled."
    )

    a, b, c, d = st.columns(4)

    a.markdown('<div class="info-panel"><h3>°C</h3><p>Temperature</p></div>',
               unsafe_allow_html=True)
    b.markdown('<div class="info-panel"><h3>%</h3><p>Humidity</p></div>',
               unsafe_allow_html=True)
    c.markdown('<div class="info-panel"><h3>⌛</h3><p>Storage duration</p></div>',
               unsafe_allow_html=True)
    d.markdown('<div class="info-panel"><h3>CO₂</h3><p>Carbon dioxide</p></div>',
               unsafe_allow_html=True)

with tab3:
    st.subheader("Independent prediction architecture")
    st.write(
        "AgriFreshNET and IntelliStore operate as separate prediction "
        "systems. Their outputs can be presented together for a broader "
        "view of food quality, without implying a trained fusion model."
    )

    st.code(
        "Food Image  →  AgriFreshNET  →  Freshness Prediction\n\n"
        "Storage Data →  IntelliStore  →  Spoilage Prediction",
        language="text"
    )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    FRESHGUARD AI &nbsp; | &nbsp; FOOD INTELLIGENCE REIMAGINED<br>
    <span style="color:#45675f;">
        Vision Intelligence • Environmental Intelligence • Data-driven Insights
    </span>
</div>
""", unsafe_allow_html=True)

