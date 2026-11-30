
import streamlit as st

st.set_page_config(
    page_title="FreshGuard AI | Intelligence Platform",
    page_icon="🥬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #050b12;
    --surface: #0b1520;
    --surface2: #101f2c;
    --teal: #00f5c8;
    --cyan: #38dfff;
    --green: #00d995;
    --muted: #8296a8;
    --white: #edf9ff;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

h1, h2, h3, h4,
.hero h1,
.section-title,
.model-title {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.6px;
}

h1 { font-weight: 700 !important; }
h2, h3, h4 { font-weight: 600 !important; }

p, label, button, input, textarea {
    font-family: 'DM Sans', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%, rgba(0,245,200,.09), transparent 30%),
        radial-gradient(ellipse at 95% 15%, rgba(56,223,255,.08), transparent 28%),
        #050b12;
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #080f18;
    border-right: 1px solid rgba(0,245,200,.13);
}

[data-testid="stSidebar"] * {
    color: #eaf7fa;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--white) !important;
}

p { color: #a8bac8; }

.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 1180px !important;
}

/* SIDEBAR */

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 23px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #edfffc;
}

.brand span { color: var(--teal); }

.brand-sub {
    font-size: 9px;
    letter-spacing: 2.5px;
    color: #668b91;
    margin-top: 3px;
}

.sidebar-note {
    background: rgba(0,245,200,.05);
    border: 1px solid rgba(0,245,200,.15);
    border-radius: 12px;
    padding: 13px;
    color: #91b2b7;
    font-size: 11px;
    line-height: 1.7;
}

/* HERO — COMMAND CENTRE */

.hero {
    position: relative;
    overflow: hidden;
    padding: 30px 34px 24px;
    border-radius: 23px;

    background:
        radial-gradient(
            circle at 83% 35%,
            rgba(0, 245, 200, 0.10),
            transparent 30%
        ),
        linear-gradient(
            115deg,
            rgba(19, 48, 62, 0.84),
            rgba(12, 31, 48, 0.80) 65%,
            rgba(14, 43, 57, 0.84)
        );

    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);

    border: 1px solid rgba(56, 223, 255, 0.25);

    box-shadow:
        0 20px 60px rgba(0, 0, 0, 0.24),
        inset 0 1px 0 rgba(255,255,255,0.08);
}

.hero-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 25px;
}

.hero-brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 17px;
    font-weight: 700;
    color: #edffff;
    letter-spacing: -0.5px;
}

.hero-brand span { color: var(--teal); }

.system-status {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 6px 11px;
    border-radius: 30px;
    background: rgba(0,217,149,.08);
    border: 1px solid rgba(0,217,149,.25);
    color: #65efbd;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1px;
}

.status-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #00d995;
    box-shadow: 0 0 9px #00d995;
}

.hero-main {
    display: grid;
    grid-template-columns: 1.35fr .65fr;
    align-items: center;
    gap: 15px;
}

.hero-content {
    position: relative;
    z-index: 2;
}

.eyebrow {
    color: var(--teal);
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 2.3px;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(34px, 4vw, 52px);
    line-height: 1.04;
    letter-spacing: -2px;
    margin: 15px 0 13px;
    color: #f2fbff;
}

.hero h1 span {
    background: linear-gradient(90deg, #00f5c8, #38dfff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    font-size: 13px;
    line-height: 1.8;
    color: #aec3ce;
    max-width: 470px;
}

.hero-visual {
    position: relative;
    min-height: 225px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.holo-orbit {
    position: absolute;
    width: 195px;
    height: 195px;
    border: 1px solid rgba(56,223,255,.38);
    border-radius: 50%;
    box-shadow: 0 0 38px rgba(0,245,200,.12);
    animation: orbit 18s linear infinite;
}
.holo-orbit:before {
    content: "";
    position: absolute;
    inset: 16px;
    border: 1px dashed rgba(0,245,200,.35);
    border-radius: 50%;
}

.holo-fruits {
    position: relative;
    z-index: 2;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
    gap: 8px;
    max-width: 175px;
    font-size: 43px;
    filter: drop-shadow(0 0 12px rgba(0,245,200,.35));
    animation: fruitFloat 6s ease-in-out infinite;
}

.holo-label {
    position: absolute;
    bottom: -15px;
    color: #64cfc9;
    font-size: 8px;
    letter-spacing: 1.7px;
}

.hero-engines {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-top: 23px;
}

.hero-engine {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 15px;
    border-radius: 13px;
    background: rgba(18, 55, 67, 0.48);
    border: 1px solid rgba(75, 215, 225, 0.20);
    transition: .25s ease;
}

.hero-engine:hover {
    background: rgba(24, 72, 81, 0.62);
    border-color: rgba(0,245,200,.45);
    transform: translateY(-2px);
}

.hero-engine-icon { font-size: 22px; }

.hero-engine-tag {
    color: #48e5d0;
    font-size: 8px;
    font-weight: 800;
    letter-spacing: 1.2px;
}

.hero-engine-name {
    color: #effaff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 14px;
    font-weight: 700;
    margin-top: 3px;
}

.hero-engine-desc {
    color: #9eb8c4;
    font-size: 10px;
    margin-top: 2px;
}

@keyframes orbit {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes fruitFloat {
    0%,100% { transform: translateY(0); }
    50% { transform: translateY(-7px); }
}

/* SECTION LABELS */

.section-eyebrow {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2.5px;
    color: var(--teal);
    margin-bottom: 7px;
}

.section-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    color: #edf9ff;
    letter-spacing: -.7px;
}

.section-description {
    color: #8298a8;
    font-size: 13px;
    margin-top: 5px;
    margin-bottom: 20px;
}

/* MODEL CARDS */

.engine-card {
    position: relative;
    overflow: hidden;
    min-height: 285px;
    padding: 27px;
    border-radius: 20px;

    background: linear-gradient(
        135deg,
        rgba(20, 43, 57, 0.78),
        rgba(9, 22, 34, 0.72)
    );

    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);

    border: 1px solid rgba(91, 226, 221, 0.20);

    box-shadow:
        0 8px 32px rgba(0, 0, 0, 0.20),
        inset 0 1px 0 rgba(255, 255, 255, 0.06);

    transition: all .3s ease;
}

.engine-card:hover {
    transform: translateY(-5px);
    border-color: rgba(0, 245, 200, 0.55);

    box-shadow:
        0 15px 45px rgba(0, 245, 200, 0.10),
        inset 0 1px 0 rgba(255, 255, 255, 0.10);
}

.engine-card.vision { border-top: 2px solid #00f5c8; }
.engine-card.storage { border-top: 2px solid #38dfff; }

.engine-icon {
    font-size: 31px;
    margin-bottom: 17px;
}

.engine-tag {
    color: #00eac4;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 2px;
}

.storage .engine-tag { color: #38dfff; }

.engine-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 25px;
    font-weight: 700;
    color: #f1fbff;
    margin: 8px 0;
}

.engine-description {
    font-size: 13px;
    line-height: 1.8;
    color: #9cb0bf;
    min-height: 70px;
}

.engine-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-top: 1px solid rgba(255,255,255,.08);
    margin-top: 19px;
    padding-top: 15px;
}

.engine-stat {
    color: #d8e9ed;
    font-size: 12px;
    font-weight: 700;
}

.engine-status {
    color: #00e5ae;
    font-size: 10px;
    letter-spacing: 1px;
}

/* OVERVIEW METRICS */

.metric-panel {
    background: linear-gradient(
        135deg,
        rgba(25, 65, 78, 0.58),
        rgba(12, 35, 52, 0.52)
    );

    backdrop-filter: blur(10px) saturate(145%);
    -webkit-backdrop-filter: blur(10px) saturate(145%);

    border: 1px solid rgba(100, 230, 255, 0.25);
    border-radius: 16px;
    padding: 19px;
    min-height: 105px;

    box-shadow:
        0 8px 28px rgba(0, 0, 0, 0.16),
        inset 0 1px 0 rgba(255, 255, 255, 0.10);

    transition: all 0.25s ease;
}

.metric-panel:hover {
    border-color: rgba(0, 245, 200, 0.48);
    transform: translateY(-3px);
    box-shadow:
        0 12px 32px rgba(0, 245, 200, 0.10),
        inset 0 1px 0 rgba(255, 255, 255, 0.13);
}

.metric-label {
    font-size: 10px;
    letter-spacing: 1.5px;
    color: #8198a8;
    text-transform: uppercase;
}

.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    color: #edffff;
    margin-top: 9px;
}

.metric-caption {
    font-size: 10px;
    color: #00dcb8;
    margin-top: 3px;
}

/* PERFORMANCE */

.performance-panel {
    background: linear-gradient(
        135deg,
        rgba(25, 65, 78, 0.58),
        rgba(12, 35, 52, 0.52)
    );

    backdrop-filter: blur(10px) saturate(145%);
    -webkit-backdrop-filter: blur(10px) saturate(145%);

    border: 1px solid rgba(100, 230, 255, 0.25);
    border-radius: 18px;
    padding: 21px;

    box-shadow:
        0 8px 28px rgba(0, 0, 0, 0.16),
        inset 0 1px 0 rgba(255, 255, 255, 0.10);
}

.performance-title {
    color: #f0fbff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 16px;
    font-weight: 700;
}

.performance-sub {
    color: #a4b7c5;
    font-size: 11px;
    margin-top: 5px;
}

/* NAVIGATION BUTTONS */

div.stButton > button,
div[data-testid="stPageLink"] a {
    background: #102331 !important;
    color: #eaffff !important;
    border: 1px solid #24515b !important;
    border-radius: 8px;
    font-size: 13px !important;
    font-weight: 600;
    padding: 6px 12px !important;
    min-height: 0 !important;
    transition: all .25s ease;
}

div.stButton > button:hover,
div[data-testid="stPageLink"] a:hover {
    background: #153b43 !important;
    border-color: #00d9bd !important;
    box-shadow: 0 0 18px rgba(0,245,200,.13);
    transform: translateY(-1px);
    color: #ffffff !important;
}

div[data-testid="stPageLink"] a p {
    color: #eaffff !important;
}

/* PROGRESS BAR */

div[data-testid="stProgress"] > div {
    background: #172633 !important;
    border-radius: 20px;
}

div[data-testid="stProgress"] div[role="progressbar"] > div {
    background: linear-gradient(90deg, #00b99a, #38dfff) !important;
}

div[data-testid="stMetric"] {
    padding: 10px !important;
}

div[data-testid="stMetricValue"] {
    font-size: 1.7rem !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.8rem;
}

h1 { font-size: 2.2rem !important; }
h2 { font-size: 1.55rem !important; }
h3 { font-size: 1.15rem !important; }

/* FLOATING FRUIT BACKGROUND */

.fruit-float-layer {
    position: fixed;
    inset: 0;
    overflow: hidden;
    pointer-events: none;
    z-index: 0;
}

.fruit-float {
    position: absolute;
    opacity: 0.28;
    font-size: 43px;
    animation: fruitFloat 18s ease-in-out infinite;
    filter: saturate(1.25) drop-shadow(0 0 10px rgba(0,245,200,.22));
    user-select: none;
}

.fruit-float:nth-child(1) { top:16%; left:8%; animation-delay:0s; }
.fruit-float:nth-child(2) { top:30%; right:9%; animation-delay:-4s; font-size:48px; }
.fruit-float:nth-child(3) { top:65%; left:13%; animation-delay:-8s; font-size:38px; }
.fruit-float:nth-child(4) { top:78%; right:14%; animation-delay:-12s; }
.fruit-float:nth-child(5) { top:48%; right:25%; animation-delay:-6s; font-size:36px; }
.fruit-float:nth-child(6) { top:12%; right:38%; animation-delay:-10s; font-size:40px; }
.fruit-float:nth-child(7) { top:42%; left:25%; font-size:39px; animation-delay:-3s; }
.fruit-float:nth-child(8) { top:85%; left:43%; font-size:35px; animation-delay:-9s; }
.fruit-float:nth-child(9) { top:22%; left:65%; font-size:42px; animation-delay:-13s; }
.fruit-float:nth-child(10) { top:58%; left:82%; font-size:37px; animation-delay:-7s; }
.fruit-float:nth-child(11) { top:8%; left:28%; font-size:36px; animation-delay:-5s; }
.fruit-float:nth-child(12) { top:72%; left:72%; font-size:44px; animation-delay:-11s; }
.fruit-float:nth-child(13) { top:38%; left:48%; font-size:32px; animation-delay:-2s; }
.fruit-float:nth-child(14) { top:92%; left:25%; font-size:38px; animation-delay:-14s; }
.fruit-float:nth-child(15) { top:55%; left:4%; font-size:38px; animation-delay:-6s; }
.fruit-float:nth-child(16) { top:10%; left:52%; font-size:34px; animation-delay:-12s; }
.fruit-float:nth-child(17) { top:88%; right:5%; font-size:40px; animation-delay:-3s; }
.fruit-float:nth-child(18) { top:62%; left:56%; font-size:36px; animation-delay:-15s; }

@keyframes fruitFloat {
    0%, 100% { transform: translateY(0px) rotate(-5deg); }
    50% { transform: translateY(-18px) rotate(5deg); }
}

@media (prefers-reduced-motion: reduce) {
    .fruit-float, .holo-fruits, .holo-orbit {
        animation: none;
    }
}

/* RESPONSIVE */

@media (max-width: 700px) {
    .hero { padding: 23px 19px; }
    .hero-main { grid-template-columns: 1fr; }
    .hero-visual { min-height: 130px; }
    .hero-engines { grid-template-columns: 1fr; }
    .hero h1 { font-size: 37px; }
}

/* DIVIDER AND FOOTER */

hr {
    border-color: rgba(255,255,255,.08) !important;
}

.footer {
    text-align: center;
    padding: 28px 0 5px;
    color: #627c8a;
    font-size: 10px;
    letter-spacing: 1.3px;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# FLOATING FRUIT BACKGROUND
# =====================================================

st.html("""
<div class="fruit-float-layer" aria-hidden="true">
    <span class="fruit-float">🍎</span>
    <span class="fruit-float">🍌</span>
    <span class="fruit-float">🍇</span>
    <span class="fruit-float">🥭</span>
    <span class="fruit-float">🍋</span>
    <span class="fruit-float">🍓</span>
    <span class="fruit-float">🍊</span>
    <span class="fruit-float">🍍</span>
    <span class="fruit-float">🍒</span>
    <span class="fruit-float">🍑</span>
    <span class="fruit-float">🍉</span>
    <span class="fruit-float">🍐</span>
    <span class="fruit-float">🫐</span>
    <span class="fruit-float">🥝</span>
    <span class="fruit-float">🍍</span>
    <span class="fruit-float">🍈</span>
    <span class="fruit-float">🍊</span>
    <span class="fruit-float">🍒</span>
</div>
""")


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:
    st.markdown("""
    <div class="brand">FRESH<span>GUARD</span> AI</div>
    <div class="brand-sub">FOOD INTELLIGENCE PLATFORM</div>
    """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.markdown("### EXPLORE")

    st.page_link("Home.py", label="Overview", icon="🏠")
    st.page_link("pages/1_AgriFreshNET.py", label="AgriFreshNET", icon="📷")
    st.page_link("pages/2_IntelliStore.py", label="IntelliStore", icon="🌡️")
    st.page_link("pages/3_Analytics.py", label="Analytics", icon="📊")
    st.page_link("pages/4_Batch_Analysis.py", label="Batch Analysis", icon="📁")

    st.divider()

    st.markdown("""
    <div class="sidebar-note">
    <span style="color:#00f5c8;font-weight:800;">SYSTEM ARCHITECTURE</span><br><br>
    ◈ Vision intelligence<br>
    ◈ Environmental intelligence<br>
    ◈ Independent prediction engines<br><br>
    <span style="color:#607e8a;">Research-oriented AI platform</span>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# HERO — COMMAND CENTRE + DUAL ENGINE
# =====================================================

st.html("""
<div class="hero">

    <div class="hero-top">
        <div class="hero-brand">
            FRESH<span>GUARD</span> AI
        </div>

        <div class="system-status">
            <span class="status-dot"></span>
            SYSTEM ONLINE
        </div>
    </div>

    <div class="hero-main">

        <div class="hero-content">

            <div class="eyebrow">
                NEXT-GENERATION FOOD INTELLIGENCE
            </div>

            <h1>
                FOOD QUALITY.<br>
                <span>REIMAGINED.</span>
            </h1>

            <div class="hero-description">
                See beyond appearance. Decode storage conditions.
                Predict food spoilage through two independent
                machine learning engines.
            </div>

        </div>

        <div class="hero-visual">

            <div class="holo-orbit"></div>

            <div class="holo-fruits">
                <span>🍎</span>
                <span>🍇</span>
                <span>🍓</span>
                <span>🍊</span>
            </div>

            <div class="holo-label">
                HOLOGRAPHIC FOOD SCAN
            </div>

        </div>

    </div>

    <div class="hero-engines">

        <div class="hero-engine">
            <div class="hero-engine-icon">◈ 📷</div>
            <div>
                <div class="hero-engine-tag">01 / VISION ENGINE</div>
                <div class="hero-engine-name">AgriFreshNET</div>
                <div class="hero-engine-desc">
                    24-class visual freshness classification
                </div>
            </div>
        </div>

        <div class="hero-engine">
            <div class="hero-engine-icon">◈ 🌡️</div>
            <div>
                <div class="hero-engine-tag">02 / STORAGE ENGINE</div>
                <div class="hero-engine-name">IntelliStore</div>
                <div class="hero-engine-desc">
                    Environmental spoilage prediction
                </div>
            </div>
        </div>

    </div>

</div>
""")


# =====================================================
# PLATFORM OVERVIEW
# =====================================================

st.markdown(
    '<div class="section-eyebrow">PLATFORM AT A GLANCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">Intelligence overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Two independent models powering the FreshGuard AI ecosystem.</div>',
    unsafe_allow_html=True
)

m1, m2, m3, m4 = st.columns(4, gap="medium")

metrics = [
    ("01", "AI ENGINES", "2", "Independent models"),
    ("02", "VISION CLASSES", "24", "8 food categories"),
    ("03", "IMAGE DATASET", "14,033", "Training and evaluation images"),
    ("04", "STORAGE RECORDS", "250", "Laboratory observations")
]

for col, item in zip([m1, m2, m3, m4], metrics):
    with col:
        st.markdown(f"""
        <div class="metric-panel">
            <div class="metric-label">{item[1]}</div>
            <div class="metric-value">{item[2]}</div>
            <div class="metric-caption">{item[3]}</div>
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.write("")
st.divider()


# =====================================================
# INTELLIGENCE ENGINES
# =====================================================

st.markdown(
    '<div class="section-eyebrow">CORE TECHNOLOGY</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">Meet your intelligence engines.</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Choose an engine to start analysing food quality.</div>',
    unsafe_allow_html=True
)

vision_col, storage_col = st.columns(2, gap="large")

with vision_col:
    st.markdown("""
    <div class="engine-card vision">
        <div class="engine-icon">◈ 📷</div>
        <div class="engine-tag">01 / COMPUTER VISION</div>
        <div class="engine-title">AgriFreshNET</div>
        <div class="engine-description">
            Upload a food image and let the deep learning model
            identify its food category and estimate its freshness stage.
        </div>
        <div class="engine-footer">
            <div class="engine-stat">24 classification classes</div>
            <div class="engine-status">● MODEL AVAILABLE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/1_AgriFreshNET.py",
        label="Launch AgriFreshNET",
        icon="↗",
        use_container_width=True
    )

with storage_col:
    st.markdown("""
    <div class="engine-card storage">
        <div class="engine-icon">◈ 🌡️</div>
        <div class="engine-tag">02 / ENVIRONMENTAL INTELLIGENCE</div>
        <div class="engine-title">IntelliStore</div>
        <div class="engine-description">
            Evaluate storage conditions using temperature, humidity,
            carbon dioxide concentration and storage duration.
        </div>
        <div class="engine-footer">
            <div class="engine-stat">5 model input variables</div>
            <div class="engine-status" style="color:#38dfff;">● MODEL AVAILABLE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/2_IntelliStore.py",
        label="Launch IntelliStore",
        icon="↗",
        use_container_width=True
    )

st.write("")
st.divider()


# =====================================================
# PERFORMANCE
# =====================================================

st.markdown(
    '<div class="section-eyebrow">MODEL EVALUATION</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">Performance snapshot.</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="section-description">
Held-out test-set results. Each model was evaluated on a different dataset.
These figures should not be interpreted as a direct head-to-head benchmark.
</div>
""", unsafe_allow_html=True)

p1, p2 = st.columns(2, gap="large")

with p1:
    st.markdown("""
    <div class="performance-panel">
        <div class="performance-title">📷 AgriFreshNET</div>
        <div class="performance-sub">Custom CNN · 2,765 test images</div>
    </div>
    """, unsafe_allow_html=True)

    st.metric("Test Accuracy", "87.34%")
    st.progress(0.8734)
    st.caption("Macro F1-score: 86.66%")

with p2:
    st.markdown("""
    <div class="performance-panel">
        <div class="performance-title">🌡️ IntelliStore</div>
        <div class="performance-sub">Linear SVM · 48 test observations</div>
    </div>
    """, unsafe_allow_html=True)

    st.metric("Test Accuracy", "85.42%")
    st.progress(0.8542)
    st.caption("F1-score: 83.72%")

st.write("")

st.page_link(
    "pages/3_Analytics.py",
    label="Explore detailed model analytics",
    icon="📊"
)

st.divider()


# =====================================================
# BATCH ANALYSIS
# =====================================================

left, right = st.columns([1.5, 1], gap="large")

with left:
    st.markdown(
        '<div class="section-eyebrow">BULK INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="section-heading">Analyse beyond a single sample.</div>
    <p style="font-size:13px;line-height:1.8;color:#91a8b7;">
    Process multiple storage observations in one workflow.
    Upload a CSV, generate individual IntelliStore predictions,
    and export the resulting analysis.
    </p>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/4_Batch_Analysis.py",
        label="Open Batch Analysis",
        icon="📁"
    )

with right:
    st.markdown("""
    <div class="engine-card" style="min-height:180px;">
        <div class="engine-icon">📂</div>
        <div class="engine-tag">INTELLISTORE WORKFLOW</div>
        <div class="engine-title" style="font-size:20px;">Batch Processing</div>
        <div class="engine-description" style="min-height:0;">
            CSV upload · Bulk prediction · Result export
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    FRESHGUARD AI &nbsp; · &nbsp; FOOD INTELLIGENCE REIMAGINED<br><br>
    VISION INTELLIGENCE &nbsp; | &nbsp;
    ENVIRONMENTAL INTELLIGENCE &nbsp; | &nbsp;
    DATA-DRIVEN INSIGHTS
</div>
""", unsafe_allow_html=True)


