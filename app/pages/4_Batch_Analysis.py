
import streamlit as st
import pandas as pd
from pathlib import Path
import sys

# Project path
ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.intellistore.inference import predict_spoilage

st.set_page_config(
    page_title="Batch Analysis | FreshGuard AI",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# THEME & STYLING
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 85% 8%, rgba(30, 115, 150, 0.13), transparent 35%),
        radial-gradient(ellipse at 5% 45%, rgba(24, 174, 165, 0.08), transparent 35%),
        linear-gradient(135deg, #071321, #0b1b2b 55%, #091827);
    color: #e6f1f7;
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #e8f8ff !important;
}

p, label, span {
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(20, 48, 66, 0.85), rgba(12, 32, 49, 0.85));
    border: 1px solid rgba(78, 196, 207, 0.2);
    padding: 17px;
    border-radius: 15px;
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(64, 225, 218, 0.65);
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 220, 210, 0.09);
}

div[data-testid="stMetric"] label {
    color: #91aebd !important;
}

div[data-testid="stMetricValue"] {
    color: #e7fbff !important;
    font-family: 'Space Grotesk', sans-serif;
}

.stButton > button {
    background: linear-gradient(100deg, #22d3c5, #4ba9e8);
    color: #061521;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    box-shadow: 0 0 22px rgba(34, 211, 197, 0.3);
    transform: translateY(-2px);
    color: #061521;
}

.stDownloadButton > button {
    background: rgba(23, 69, 83, 0.75);
    color: #8ff8ed;
    border: 1px solid rgba(66, 232, 213, 0.3);
    border-radius: 9px;
}

.stDownloadButton > button:hover {
    border-color: #42e8d5;
    color: #ffffff;
}

div[data-testid="stFileUploader"] {
    background: rgba(13, 34, 51, 0.55);
    border: 1px dashed rgba(67, 211, 218, 0.4);
    border-radius: 15px;
    padding: 15px;
}

div[data-testid="stFileUploader"]:hover {
    border-color: #42e8d5;
}

hr {
    border-color: rgba(100, 170, 190, 0.17);
}

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(66, 232, 213, 0.15);
    border-radius: 12px;
    overflow: hidden;
}

section[data-testid="stSidebar"] {
    background: #081725;
}

/* Compact section labels */
.section-label {
    color: #6edfd9;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.76rem;
    letter-spacing: 2px;
    font-weight: 700;
    margin-bottom: 8px;
}

/* Hero */
.batch-hero {
    position: relative;
    overflow: hidden;
    min-height: 205px;
    padding: 23px 28px;
    border-radius: 20px;
    border: 1px solid rgba(78, 206, 216, 0.24);
    background:
        radial-gradient(circle at 82% 45%, rgba(30, 197, 210, 0.14), transparent 30%),
        linear-gradient(115deg, rgba(17, 46, 65, 0.95), rgba(9, 26, 43, 0.94));
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.18);
}

.batch-hero::before {
    content: "";
    position: absolute;
    width: 230px;
    height: 230px;
    right: 10%;
    top: -130px;
    border-radius: 50%;
    background: rgba(44, 213, 215, 0.09);
    filter: blur(35px);
}

.batch-heading {
    position: relative;
    z-index: 2;
}

.batch-heading h1 {
    font-size: 2rem;
    margin: 5px 0 8px 0;
    letter-spacing: -1px;
}

.batch-heading p {
    color: #a6bdcc;
    font-size: 0.91rem;
    margin: 0;
}

.online-tag {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 5px 11px;
    border: 1px solid rgba(66, 232, 213, 0.3);
    border-radius: 20px;
    color: #73e8d8;
    font-size: 0.68rem;
    letter-spacing: 1.5px;
    background: rgba(25, 167, 158, 0.1);
}

.online-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #4df5c8;
    box-shadow: 0 0 9px #4df5c8;
}

/* Batch hologram */
.batch-hologram {
    width: 175px;
    height: 155px;
    flex-shrink: 0;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
}

.batch-orbit {
    position: absolute;
    width: 130px;
    height: 130px;
    border: 1px solid rgba(67, 220, 231, 0.35);
    border-radius: 50%;
    transform: rotateX(65deg);
    animation: batchRotate 10s linear infinite;
}

.batch-orbit.two {
    width: 108px;
    height: 108px;
    border-color: rgba(139, 112, 255, 0.5);
    transform: rotateX(65deg) rotateZ(65deg);
    animation: batchReverse 12s linear infinite;
}

.batch-orbit.three {
    width: 155px;
    height: 155px;
    border-style: dashed;
    border-color: rgba(60, 211, 204, 0.2);
    animation: batchRotate 18s linear infinite;
}

.batch-core {
    width: 70px;
    height: 70px;
    border-radius: 19px;
    background: linear-gradient(145deg, rgba(49, 218, 217, 0.2), rgba(103, 91, 226, 0.18));
    border: 1px solid rgba(111, 240, 237, 0.65);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 31px;
    box-shadow: 0 0 28px rgba(41, 217, 213, 0.25), inset 0 0 18px rgba(76, 204, 222, 0.15);
    animation: coreFloat 3s ease-in-out infinite;
    z-index: 2;
}

.batch-particle {
    position: absolute;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #58f2e2;
    box-shadow: 0 0 12px #58f2e2;
}

.batch-particle.p1 { top: 13px; left: 40px; }
.batch-particle.p2 { bottom: 20px; right: 32px; background: #a58bff; box-shadow: 0 0 12px #a58bff; }
.batch-particle.p3 { top: 38px; right: 16px; width: 5px; height: 5px; }

@keyframes batchRotate {
    from { transform: rotateX(65deg) rotateZ(0deg); }
    to { transform: rotateX(65deg) rotateZ(360deg); }
}

@keyframes batchReverse {
    from { transform: rotateX(65deg) rotateZ(360deg); }
    to { transform: rotateX(65deg) rotateZ(0deg); }
}

@keyframes coreFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-7px); }
}

/* Upload hologram */
.upload-portal {
    min-height: 205px;
    height: 100%;
    border-radius: 16px;
    border: 1px solid rgba(89, 201, 222, 0.25);
    background:
        radial-gradient(circle at 50% 45%, rgba(45, 177, 207, 0.14), transparent 55%),
        linear-gradient(145deg, rgba(17, 47, 66, 0.75), rgba(12, 29, 48, 0.9));
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
    text-align: center;
    padding: 15px;
}

.upload-portal::before {
    content: "";
    position: absolute;
    width: 110px;
    height: 110px;
    border: 1px dashed rgba(90, 220, 229, 0.3);
    border-radius: 50%;
    animation: batchRotate 15s linear infinite;
}

.upload-symbol {
    position: relative;
    z-index: 2;
    width: 65px;
    height: 65px;
    border-radius: 18px;
    border: 1px solid rgba(93, 224, 232, 0.55);
    background: rgba(42, 173, 201, 0.13);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    box-shadow: 0 0 25px rgba(47, 199, 217, 0.16);
    animation: coreFloat 3s ease-in-out infinite;
}

.upload-arrow {
    position: absolute;
    z-index: 3;
    top: 25px;
    right: 25%;
    font-size: 19px;
    color: #8df8ec;
    animation: arrowFloat 2s ease-in-out infinite;
}

@keyframes arrowFloat {
    0%, 100% { transform: translateY(0); opacity: 0.6; }
    50% { transform: translateY(-8px); opacity: 1; }
}

.upload-portal h4 {
    color: #c8f9f5;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.94rem;
    margin: 12px 0 4px;
    position: relative;
    z-index: 2;
}

.upload-portal p {
    color: #91aebf;
    font-size: 0.73rem;
    margin: 0;
    position: relative;
    z-index: 2;
}

/* Result hologram */
.result-flow {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    padding: 13px;
    border-radius: 14px;
    border: 1px solid rgba(79, 205, 212, 0.2);
    background: linear-gradient(100deg, rgba(17, 48, 67, 0.8), rgba(17, 34, 61, 0.8));
    margin: 8px 0 18px;
}

.flow-node {
    width: 49px;
    height: 49px;
    border-radius: 13px;
    background: rgba(55, 199, 204, 0.12);
    border: 1px solid rgba(79, 220, 218, 0.35);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    box-shadow: 0 0 14px rgba(40, 207, 204, 0.08);
}

.flow-line {
    width: 35px;
    height: 2px;
    background: linear-gradient(90deg, #36d5cf, #a18cff);
    position: relative;
}

.flow-line::after {
    content: "";
    position: absolute;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #a5f7ee;
    top: -2px;
    left: 0;
    box-shadow: 0 0 9px #7af8ee;
    animation: flowMove 1.7s linear infinite;
}

@keyframes flowMove {
    from { left: 0; }
    to { left: 100%; }
}

.flow-caption {
    color: #9bbac9;
    font-size: 0.7rem;
    letter-spacing: 1px;
}

/* Hover effects */
.batch-hero, .upload-portal, .result-flow {
    transition: all 0.3s ease;
}

.upload-portal:hover {
    border-color: rgba(89, 235, 226, 0.65);
    box-shadow: 0 0 24px rgba(34, 211, 197, 0.1);
    transform: translateY(-3px);
}

@media (max-width: 700px) {
    .batch-hero {
        padding: 20px;
    }
    .batch-heading h1 {
        font-size: 1.5rem;
    }
    .batch-hologram {
        width: 115px;
        transform: scale(0.8);
    }
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO
# --------------------------------------------------

st.html("""
<div class="batch-hero">
    <div class="batch-heading">
        <div class="online-tag">
            <span class="online-dot"></span>
            BATCH INTELLIGENCE ONLINE
        </div>
        <h1>Batch CSV Analysis</h1>
        <p>Analyse multiple food-storage records simultaneously using IntelliStore.</p>
    </div>

    <div class="batch-hologram">
        <div class="batch-orbit"></div>
        <div class="batch-orbit two"></div>
        <div class="batch-orbit three"></div>
        <div class="batch-core">📊</div>
        <div class="batch-particle p1"></div>
        <div class="batch-particle p2"></div>
        <div class="batch-particle p3"></div>
    </div>
</div>
""")

st.write("")

st.caption(
    "Environmental storage analysis only • No food-image analysis or live IoT sensor feed"
)


# --------------------------------------------------
# INPUT CONFIGURATION
# --------------------------------------------------

required_columns = ["Fruit", "Temp", "Humidity", "CO2", "Days"]

valid_fruits = [
    "Apple", "Banana", "Grapes", "Jackfruit", "Lemon",
    "Litchi", "Mango", "Papaya", "Plum", "Tomato"
]


# --------------------------------------------------
# CSV TEMPLATE
# --------------------------------------------------

st.markdown('<div class="section-label">01 / DATA TEMPLATE</div>', unsafe_allow_html=True)
st.subheader("Prepare your dataset")

template = pd.DataFrame([
    {
        "Fruit": "Apple",
        "Temp": 22,
        "Humidity": 62,
        "CO2": 402,
        "Days": 6
    },
    {
        "Fruit": "Banana",
        "Temp": 24,
        "Humidity": 65,
        "CO2": 405,
        "Days": 8
    }
])

template_col, template_info = st.columns([1, 2])

with template_col:
    st.download_button(
        label="⬇️ Download CSV Template",
        data=template.to_csv(index=False).encode("utf-8"),
        file_name="freshguard_batch_template.csv",
        mime="text/csv",
        use_container_width=True
    )

with template_info:
    st.caption(
        "Required columns: Fruit, Temp, Humidity, CO2 and Days. "
        "Keep the column names unchanged."
    )

st.divider()


# --------------------------------------------------
# UPLOAD AREA
# --------------------------------------------------

st.markdown('<div class="section-label">02 / DATA INGESTION</div>', unsafe_allow_html=True)
st.subheader("Upload storage dataset")

upload_col, portal_col = st.columns([1.45, 0.85], gap="large")

with upload_col:
    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"],
        help="Upload a CSV containing the required storage features."
    )

    st.caption("CSV format • Maximum file size: 200 MB")

with portal_col:
    st.html("""
    <div class="upload-portal">
        <div class="upload-arrow">↥</div>
        <div class="upload-symbol">📄</div>
        <h4>DATA UPLOAD PORTAL</h4>
        <p>Feed your dataset into the analysis engine</p>
    </div>
    """)


# --------------------------------------------------
# CSV PROCESSING & VALIDATION
# --------------------------------------------------

if uploaded_file is not None:

    try:
        data = pd.read_csv(uploaded_file)

        st.write("### Uploaded Dataset")
        st.dataframe(data.head(10), use_container_width=True)

        missing_columns = [
            col for col in required_columns
            if col not in data.columns
        ]

        if missing_columns:
            st.error(
                f"Missing required columns: {', '.join(missing_columns)}"
            )

        elif data.empty:
            st.error("The uploaded CSV contains no records.")

        else:
            st.success(f"Successfully loaded {len(data)} records.")

            if len(data) > 10000:
                st.warning(
                    "The dataset contains more than 10,000 records. "
                    "Consider uploading a smaller batch."
                )

            # Validate input values
            processed_input = data[required_columns].copy()

            processed_input["Fruit"] = (
                processed_input["Fruit"]
                .astype("string")
                .str.strip()
                .str.title()
            )

            numeric_columns = ["Temp", "Humidity", "CO2", "Days"]

            for col in numeric_columns:
                processed_input[col] = pd.to_numeric(
                    processed_input[col], errors="coerce"
                )

            invalid_rows = processed_input.isna().any(axis=1)

            invalid_fruits = ~processed_input["Fruit"].isin(valid_fruits)

            invalid_rows = invalid_rows | invalid_fruits

            # Check observed dataset ranges
            range_checks = (
                processed_input["Temp"].between(17, 30)
                & processed_input["Humidity"].between(43, 78)
                & processed_input["CO2"].between(395, 420)
                & processed_input["Days"].between(1, 20)
            )

            out_of_range = ~range_checks.fillna(False)

            st.write("### Data Validation")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Records", len(data))
            col2.metric("Invalid Records", int(invalid_rows.sum()))
            col3.metric("Out-of-Range Records", int(out_of_range.sum()))

            if invalid_rows.any():
                st.error(
                    "Some rows contain missing values, non-numeric inputs, "
                    "or unsupported fruit names. Correct these rows and upload again."
                )

            elif out_of_range.any():
                st.warning(
                    "Some records fall outside the ranges observed in the "
                    "training dataset. Predictions for these records may be "
                    "less reliable."
                )

            if not invalid_rows.any():

                st.caption(
                    "Observed training-data ranges: Temperature 17–30 °C, "
                    "Humidity 43–78%, CO₂ 395–420 ppm, Storage duration 1–20 days."
                )

                if st.button("🚀 Analyse All Records", use_container_width=True):

                    results = []
                    progress = st.progress(0)
                    status = st.empty()

                    for i, (_, row) in enumerate(processed_input.iterrows()):

                        try:
                            prediction = predict_spoilage(
                                fruit=row["Fruit"],
                                temperature=row["Temp"],
                                humidity=row["Humidity"],
                                co2=row["CO2"],
                                days=row["Days"]
                            )

                            results.append({
                                "Prediction": prediction["prediction"],
                                "Confidence (%)": prediction["confidence"],
                                "Spoilage Probability (%)": prediction[
                                    "spoiled_probability"
                                ],
                                "Status": (
                                    "Out of Training Range"
                                    if out_of_range.iloc[i]
                                    else "Within Training Range"
                                )
                            })

                        except Exception as error:
                            st.error(
                                f"Prediction failed for row {i + 1}: {error}"
                            )
                            results = []
                            break

                        progress.progress((i + 1) / len(processed_input))
                        status.write(
                            f"Analysing record {i + 1} of {len(processed_input)}..."
                        )

                    if len(results) == len(processed_input):

                        result_df = pd.concat(
                            [
                                data.reset_index(drop=True),
                                pd.DataFrame(results)
                            ],
                            axis=1
                        )

                        st.session_state["batch_results"] = result_df

                        status.success("Batch analysis completed!")

            # --------------------------------------------------
            # RESULTS
            # --------------------------------------------------

            if "batch_results" in st.session_state:

                result_df = st.session_state["batch_results"]

                st.divider()

                st.markdown(
                    '<div class="section-label">03 / INTELLIGENCE OUTPUT</div>',
                    unsafe_allow_html=True
                )

                st.subheader("Batch Prediction Results")

                st.html("""
                <div class="result-flow">
                    <div class="flow-node">📄</div>
                    <div class="flow-line"></div>
                    <div class="flow-node">🧠</div>
                    <div class="flow-line"></div>
                    <div class="flow-node">📈</div>
                    <div style="margin-left: 8px;">
                        <div class="flow-caption">DATA → MODEL → PREDICTIONS</div>
                    </div>
                </div>
                """)

                spoiled_count = int(
                    (result_df["Prediction"] == "Spoiled").sum()
                )

                safe_count = int(
                    (result_df["Prediction"] == "Not Spoiled").sum()
                )

                metric1, metric2, metric3 = st.columns(3)

                metric1.metric("Total Analysed", len(result_df))
                metric2.metric("Predicted Not Spoiled", safe_count)
                metric3.metric("Predicted Spoiled", spoiled_count)

                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    label="⬇️ Download Prediction Results",
                    data=result_df.to_csv(index=False).encode("utf-8"),
                    file_name="freshguard_batch_predictions.csv",
                    mime="text/csv",
                    use_container_width=True
                )

                st.caption(
                    "Predictions are model-based estimates, not food-safety "
                    "certification. IntelliStore was trained on a small "
                    "laboratory dataset, so external validation is required."
                )

    except Exception as error:
        st.error(f"Unable to read the uploaded CSV: {error}")

else:
    st.info("Upload a CSV file to begin batch analysis.")


