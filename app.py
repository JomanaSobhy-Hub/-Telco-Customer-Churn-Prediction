
import streamlit as st
import pandas as pd
import joblib

# =========================================
# 1. PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="ChurnSense | Customer Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================
# 2. CUSTOM CSS
# =========================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #f3f8fb 0%, #edf5f5 100%);
    color: #17324d;
}

/* Hide Streamlit Header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

/* Main Title */
.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #17324d;
    margin-bottom: 5px;
    letter-spacing: -1px;
}

.subtitle {
    color: #71869a;
    font-size: 16px;
    margin-bottom: 25px;
}

/* Hero */
.hero {
    background: linear-gradient(120deg, #17324d, #1b5360);
    padding: 32px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(23, 50, 77, 0.12);
}

.hero h2 {
    color: white;
    font-size: 28px;
    margin-bottom: 8px;
}

.hero p {
    color: #d7e9ec;
    font-size: 15px;
    margin-bottom: 0;
}

/* Section Titles */
h2, h3 {
    color: #17324d !important;
    font-weight: 700 !important;
}

/* Form */
[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border: 1px solid #e1ebef;
    border-radius: 18px;
    box-shadow: 0 5px 20px rgba(23, 50, 77, 0.05);
}

/* Inputs */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    border-radius: 10px;
    border-color: #dce7ec;
    background-color: #fbfdfe;
}

.stSlider [data-baseweb="slider"] {
    padding-top: 10px;
}

/* Labels */
label {
    color: #34536b !important;
    font-weight: 600 !important;
}

/* Buttons */
div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #16a085, #20b99a);
    color: white;
    border: none;
    border-radius: 12px;
    height: 52px;
    font-size: 17px;
    font-weight: 700;
    transition: 0.25s;
    width: 100%;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #117864, #159b82);
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(22, 160, 133, 0.2);
}

/* Metrics */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e1ebef;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 4px 15px rgba(23, 50, 77, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #71869a;
}

[data-testid="stMetricValue"] {
    color: #17324d;
    font-weight: 800;
}

/* Result Cards */
.result-card {
    background: white;
    border-radius: 18px;
    padding: 25px;
    border: 1px solid #e1ebef;
    box-shadow: 0 5px 20px rgba(23, 50, 77, 0.06);
    text-align: center;
    min-height: 145px;
}

.result-card h3 {
    color: #71869a !important;
    font-size: 15px;
    margin-bottom: 12px;
}

.result-card p {
    font-size: 27px;
    font-weight: 800;
    margin: 0;
}

.stProgress > div > div > div > div {
    background-color: #16a085;
}

/* Divider */
hr {
    border-color: #dce8ed;
}

/* Footer */
.footer {
    text-align: center;
    color: #8ba0ae;
    font-size: 13px;
    padding-top: 15px;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# 3. LOAD MODEL
# =========================================

@st.cache_resource
def load_model():
    return joblib.load("Churn_Final_Model.pkl")


try:
    model_bundle = load_model()

    if isinstance(model_bundle, dict):
        model = model_bundle["model"]
        threshold = model_bundle["threshold"]
    else:
        model = model_bundle
        threshold = 0.50

except Exception as e:
    st.error(f"Could not load the model: {e}")
    st.stop()


# =========================================
# 4. HERO HEADER
# =========================================

st.markdown("""
<div class="hero">
    <h2>📊 ChurnSense</h2>
    <p>
        Intelligent Customer Churn Prediction Platform
        <br>
        Analyze customer behavior and identify customers
        who may leave your telecom service.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="main-title">Customer Prediction</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Enter customer details below to generate a machine learning prediction.</p>',
    unsafe_allow_html=True
)

st.divider()


# =========================================
# 5. CUSTOMER FORM
# =========================================

st.subheader("👤 Customer Profile")
st.caption("Basic information about the customer.")

with st.form("customer_form"):

    st.markdown("#### Personal Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox("Gender", ["Female", "Male"])

    with col2:
        senior_citizen = st.selectbox(
            "Senior Citizen",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

    with col3:
        partner = st.selectbox("Has Partner?", ["Yes", "No"])

    col4, col5 = st.columns(2)

    with col4:
        dependents = st.selectbox("Has Dependents?", ["Yes", "No"])

    with col5:
        tenure = st.slider(
            "Tenure (Months)",
            min_value=0,
            max_value=72,
            value=12
        )

    st.divider()
    st.markdown("#### Services Information")

    col1, col2 = st.columns(2)

    with col1:
        phone_service = st.selectbox("Phone Service", ["Yes", "No"])

        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["Yes", "No", "No phone service"]
        )

        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )

        online_backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

    with col2:
        device_protection = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

        tech_support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )

    st.divider()
    st.markdown("#### Billing & Contract Information")

    col1, col2 = st.columns(2)

    with col1:
        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless_billing = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

    with col2:
        monthly_charges = st.number_input(
            "Monthly Charges ($)",
            min_value=0.0,
            value=70.0,
            step=1.0
        )

        total_charges = st.number_input(
            "Total Charges ($)",
            min_value=0.0,
            value=840.0,
            step=1.0
        )

    st.divider()

    submitted = st.form_submit_button(
        "🔍  Predict Customer Churn",
        use_container_width=True
    )


# =========================================
# 6. PREDICTION
# =========================================

if submitted:

    customer_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])

    try:
        probability = model.predict_proba(customer_data)[0][1]

        prediction = "Yes" if probability >= threshold else "No"

        st.divider()
        st.subheader("📈 Prediction Results")

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            st.metric(
                "Churn Probability",
                f"{probability:.2%}"
            )

        with result_col2:
            st.metric(
                "Predicted Churn",
                "YES" if prediction == "Yes" else "NO"
            )

        st.markdown("#### Customer Churn Risk")

        st.progress(float(probability))

        st.caption(
            f"Classification Threshold: {threshold:.2f}"
        )

        if prediction == "Yes":

            st.error(
                "⚠️ High Risk: This customer is predicted to leave the company."
            )

            st.markdown("""
            **Recommended Actions**
            - Offer personalized retention discounts.
            - Contact the customer to understand their concerns.
            - Provide better support and service options.
            """)

        else:

            st.success(
                "✅ Low Risk: This customer is predicted to stay."
            )

            st.info(
                "Continue providing a good customer experience "
                "to maintain customer satisfaction."
            )

        with st.expander("📋 View Customer Input Data"):
            st.dataframe(
                customer_data,
                use_container_width=True,
                hide_index=True
            )

    except Exception as e:
        st.error(f"Prediction Error: {e}")


# =========================================
# 7. FOOTER
# =========================================

st.divider()

st.markdown("""
<div class="footer">
    ChurnSense | Customer Churn Prediction
    <br>
    Powered by Machine Learning
</div>
""", unsafe_allow_html=True)
