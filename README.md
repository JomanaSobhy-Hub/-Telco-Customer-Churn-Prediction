# 📊 Telco Customer Churn Prediction

### Machine Learning | Classification | Predictive Analytics | Streamlit

An end-to-end Machine Learning project that predicts whether a telecom customer is likely to leave the company using customer demographics, subscribed services, contract details, and billing information.

\<p align="center">   \<a href="[https://g2b4whbytljfctjh3smak4.streamlit.app/](https://g2b4whbytljfctjh3smak4.streamlit.app/)">     \<img src="[https://img.shields.io/badge/🚀\_Live_Demo-Try_the_App-16A085?style=for-the-badge](https://img.shields.io/badge/🚀_Live_Demo-Try_the_App-16A085?style=for-the-badge)" alt="Live Demo">   \</a>   \<a href="[https://github.com/JomanaSobhy-Hub/-Telco-Customer-Churn-Prediction](https://github.com/JomanaSobhy-Hub/-Telco-Customer-Churn-Prediction)">     \<img src="[https://img.shields.io/badge/GitHub-Repository-17324D?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Repository-17324D?style=for-the-badge\&logo=github)" alt="GitHub Repository">   \</a> \</p>

---

## 🌐 Live Demo

**Try the application here:**

👉 [https://g2b4whbytljfctjh3smak4.streamlit.app/](https://g2b4whbytljfctjh3smak4.streamlit.app/)

Explore the interactive application, enter customer information, and get an instant churn prediction with the estimated probability and recommended retention actions.

---

## 🎯 Project Overview

Customer churn is one of the major challenges faced by telecommunications companies. Losing customers can negatively affect revenue and business growth.

The objective of this project is to build a classification model that identifies customers who are likely to leave a telecom service.

The project follows an end-to-end Machine Learning workflow, from data preprocessing and model training to evaluation, model deployment, and interactive prediction.

## ✨ Key Features

- Customer churn prediction (Yes / No).
- Churn probability estimation.
- Interactive customer information form.
- Multiple Machine Learning classification models.
- Model evaluation and performance comparison.
- Feature importance analysis.
- Personalized customer retention recommendations.
- Interactive web application built with Streamlit.

## 🛠️ Technologies & Tools

| Category                | Technologies          |
| ----------------------- | --------------------- |
| Programming Language    | Python                |
| Data Manipulation       | Pandas, NumPy         |
| Machine Learning        | Scikit-learn          |
| Data Visualization      | Matplotlib, Seaborn   |
| Model Serialization     | Joblib                |
| Web Application         | Streamlit             |
| Development Environment | Google Colab, VS Code |
| Version Control         | Git & GitHub          |

## 📂 Dataset

**Telco Customer Churn Dataset**

The dataset contains customer information, including:

- Demographic information.
- Account and contract details.
- Internet and phone services.
- Additional subscribed services.
- Monthly and total charges.
- Customer churn status.

**Dataset Dimensions:** 7,043 rows × 21 columns.

**Target Variable:** `Churn`

- `Yes`: Customer left the company.
- `No`: Customer stayed with the company.

## ⚙️ Project Workflow

### 1. Data Understanding & Exploration

- Inspected dataset structure and data types.
- Explored numerical and categorical features.
- Examined the target variable distribution.
- Identified missing values and duplicate records.

### 2. Data Preprocessing

- Removed the `customerID` column.
- Converted `TotalCharges` into a numerical feature.
- Handled missing values.
- Removed duplicate records.
- Encoded the target variable.
- Split the data into training and testing sets using stratified sampling.

### 3. Feature Engineering & Transformation

- Applied `StandardScaler` to numerical features where needed.
- Applied `OneHotEncoder` to categorical features.
- Built preprocessing pipelines using `ColumnTransformer`.

### 4. Model Training

The following classification algorithms were implemented:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)

### 5. Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- Confusion Matrix

### 6. Model Optimization

- Experimented with class weighting.
- Evaluated different classification thresholds.
- Compared standard and balanced Logistic Regression.
- Analyzed feature coefficients to understand important churn indicators.

### 7. Deployment

- Saved the trained model using Joblib.
- Developed an interactive Streamlit application.
- Deployed the application using Streamlit Community Cloud.

## 📈 Final Model Performance

**Selected Model: Balanced Logistic Regression**

| Evaluation Metric |  Score |
| ----------------- | -----: |
| Accuracy          | 74.16% |
| Precision         | 50.79% |
| Recall            | 77.96% |
| F1-Score          | 61.51% |
| ROC-AUC           | 83.98% |

### Why Balanced Logistic Regression?

The balanced Logistic Regression model was selected because it achieved a higher Recall and F1-Score compared with the original Logistic Regression model.

In customer churn prediction, identifying customers who are actually likely to leave is particularly important.

The selected model achieved a Recall of approximately 78%, helping identify a larger proportion of potential churn customers.

## 🔍 Feature Importance

The model coefficients highlighted several important churn-related features:

- `tenure`
- `Contract_Two year`
- `Contract_Month-to-month`
- `InternetService_Fiber optic`
- `TotalCharges`
- `InternetService_DSL`
- `MonthlyCharges`

These features provide useful insights into customer behavior and churn patterns.

*Note: Model coefficients indicate associations within the trained model and should not be interpreted as proof of causation.*

## 🖥️ Application Preview

The Streamlit application allows users to enter customer details, including:

- Personal information.
- Internet and phone services.
- Contract and payment information.
- Monthly and total charges.

After submitting the form, the application displays:

- Predicted churn status.
- Churn probability.
- Risk level.
- Suggested customer retention actions.

👉 [**Launch ChurnSense – Live Application**](https://g2b4whbytljfctjh3smak4.streamlit.app/)

## 📁 Project Structure

```text
Telco-Customer-Churn-Prediction/
│
├── app.py
├── Telco_Customer_Churn.ipynb
├── Churn_Final_Model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/JomanaSobhy-Hub/-Telco-Customer-Churn-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd -Telco-Customer-Churn-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔮 Future Improvements

- Hyperparameter optimization.
- Advanced feature engineering.
- Testing additional ensemble models.
- Improving churn prediction performance.
- Adding interactive data visualization dashboards.
- Exploring more customer retention strategies.

## 👩‍💻 Author

**Jomana Sobhy Khalifa**

Artificial Intelligence | Machine Learning | Python | Data Science

- GitHub: [JomanaSobhy-Hub](https://github.com/JomanaSobhy-Hub)
- Project Repository: [Telco Customer Churn Prediction](https://github.com/JomanaSobhy-Hub/-Telco-Customer-Churn-Prediction)
- Live Application: [ChurnSense](https://g2b4whbytljfctjh3smak4.streamlit.app/)

---

\<p align="center">
&#x20; \<b>Built with Python, Machine Learning & Streamlit 💚\</b>
&#x20; \<br>
&#x20; Turning customer data into actionable insights.
\</p>
