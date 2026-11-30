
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

# Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071321, #0b1f2d);
    color: #e8f5f5;
}
h1, h2, h3 {
    color: #42e8d5 !important;
}
div[data-testid="stMetric"] {
    background: rgba(15, 45, 58, 0.75);
    border: 1px solid rgba(66, 232, 213, 0.25);
    padding: 18px;
    border-radius: 12px;
}
.stButton > button {
    background: #12b8a6;
    color: #061521;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# Page heading
st.title("📊 Batch CSV Analysis")
st.markdown(
    "Analyse multiple food-storage records simultaneously using **IntelliStore**."
)

st.info(
    "This tool uses environmental storage data only. "
    "It does not analyse food images or use live IoT sensor data."
)

# Expected input columns
required_columns = ["Fruit", "Temp", "Humidity", "CO2", "Days"]

valid_fruits = [
    "Apple", "Banana", "Grapes", "Jackfruit", "Lemon",
    "Litchi", "Mango", "Papaya", "Plum", "Tomato"
]

# Downloadable CSV template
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

st.subheader("1. Download the CSV template")

st.download_button(
    label="⬇️ Download CSV Template",
    data=template.to_csv(index=False).encode("utf-8"),
    file_name="freshguard_batch_template.csv",
    mime="text/csv"
)

st.caption(
    "Required columns: Fruit, Temp, Humidity, CO2 and Days. "
    "Keep the column names unchanged."
)

st.divider()

# Upload CSV
st.subheader("2. Upload your storage dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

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
                processed_input["Fruit"].astype("string").str.strip().str.title()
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

            # Display results from the latest successful run
            if "batch_results" in st.session_state:

                result_df = st.session_state["batch_results"]

                st.divider()
                st.subheader("3. Batch Prediction Results")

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

