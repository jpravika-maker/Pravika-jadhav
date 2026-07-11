import streamlit as st
import pandas as pd
import joblib
from ucimlrepo import fetch_ucirepo
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

df = pd.read_csv("data/iris_dataset.csv")

X = df.iloc[:, :-1]
y = df.iloc[:, -1]

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Iris Flower Classification",
    page_icon="🌸",
    layout="wide"
)

# ---------------- LOAD CSS ---------------- #

def load_css():
    try:
        with open("assets/style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("style.css not found in assets folder.")

load_css()

# ---------------- LOAD DATASET ---------------- #

@st.cache_data
def load_dataset():
    iris = fetch_ucirepo(id=53)

    X = iris.data.features
    y = iris.data.targets

    df = pd.concat([X, y], axis=1)

    return df

df = load_dataset()

# ---------------- LOAD MODEL ---------------- #

@st.cache_resource
def load_model():
    return joblib.load("models/iris_model.pkl")

model = load_model()

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🌸 Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "🏠 Home",
        "📂 Dataset",
        "📊 Visualization",
        "🤖 Prediction",
        "📈 Model Performance",
        "ℹ️ About"
    ]
)

# ============================================================
# HOME
# ============================================================

if page == "🏠 Home":

    st.title("🌸 Iris Flower Classification System")

    try:
        st.image("assets/iris.jpg", use_container_width=True)
    except:
        pass

    st.markdown("""
    ## Welcome!

    This application predicts the species of an Iris flower using Machine Learning.

    ### Features

    ✅ UCI Iris Dataset

    ✅ Random Forest Model

    ✅ Interactive Dashboard

    ✅ Data Visualization

    ✅ Flower Prediction

    ✅ Model Performance
    """)

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Dataset Size", "150")

    with c2:
        st.metric("Features", "4")

    with c3:
        st.metric("Accuracy", "100%")

# ============================================================
# DATASET
# ============================================================

elif page == "📂 Dataset":

    st.title("📂 Iris Dataset")

    st.subheader("Dataset Preview")

    st.dataframe(df, use_container_width=True)

    st.subheader("Shape")

    st.write(df.shape)

    st.subheader("Columns")

    st.write(df.columns.tolist())

    st.subheader("Missing Values")

    st.write(df.isnull().sum())

    st.subheader("Statistical Summary")

    st.dataframe(df.describe())

# ============================================================
# VISUALIZATION
# ============================================================

# ============================================================
# VISUALIZATION
# ============================================================

elif page == "📊 Visualization":

    st.title("📊 Iris Dataset Visualization")

    # Pie Chart
    st.subheader("🌸 Flower Species Distribution")

    fig = px.pie(
        df,
        names="class",
        title="Distribution of Iris Species"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Scatter Plot
    st.subheader("📈 Sepal Length vs Petal Length")

    fig = px.scatter(
        df,
        x="sepal length",
        y="petal length",
        color="class",
        size="petal width",
        hover_data=["sepal width"]
    )

    st.plotly_chart(fig, use_container_width=True)

    # Histogram
    st.subheader("📊 Sepal Length Distribution")

    fig = px.histogram(
        df,
        x="sepal length",
        color="class",
        nbins=20
    )

    st.plotly_chart(fig, use_container_width=True)

    # Box Plot
    st.subheader("📦 Petal Length Box Plot")

    fig = px.box(
        df,
        x="class",
        y="petal length",
        color="class"
    )

    st.plotly_chart(fig, use_container_width=True)
# ============================================================
# PREDICTION
# ============================================================
elif page == "🤖 Prediction":

    st.title("🤖 Iris Flower Prediction")

    col1, col2 = st.columns(2)

    with col1:
        sepal_length = st.number_input(
            "Sepal Length",
            min_value=0.0,
            max_value=10.0,
            value=5.1
        )

        sepal_width = st.number_input(
            "Sepal Width",
            min_value=0.0,
            max_value=10.0,
            value=3.5
        )

    with col2:
        petal_length = st.number_input(
            "Petal Length",
            min_value=0.0,
            max_value=10.0,
            value=1.4
        )

        petal_width = st.number_input(
            "Petal Width",
            min_value=0.0,
            max_value=10.0,
            value=0.2
        )

    if st.button("🌸 Predict Flower", key="predict_btn"):

        input_data = [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]]

        prediction = model.predict(input_data)
        probability = model.predict_proba(input_data)

        flower = str(prediction[0])
        confidence = probability.max() * 100

        st.metric(
            "Prediction Confidence",
            f"{confidence:.2f}%")

        st.success(f"🌸 Prediction: {flower}")

        if "setosa" in flower.lower():

           st.image("assets/setosa.jpg", width=250)

        elif "versicolor" in flower.lower():
                  
            st.image("assets/versicolor.jpg", width=250)

        elif "virginica" in flower.lower():

            st.image("assets/virginica.jpg", width=250)

# ============================================================
# MODEL PERFORMANCE
# ============================================================

elif page == "📈 Model Performance":

    st.title("📈 Model Performance Dashboard")

    # Metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Accuracy", "100%")

    with col2:
        st.metric("Algorithm", "Random Forest")

    with col3:
        st.metric("Dataset", "150 Samples")

    st.divider()

    # Accuracy Gauge
    st.subheader("🎯 Model Accuracy")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=100,
        title={'text': "Accuracy (%)"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "green"},
            'steps': [
                {'range': [0, 50], 'color': "red"},
                {'range': [50, 80], 'color': "orange"},
                {'range': [80, 100], 'color': "lightgreen"}
            ]
        }
    ))

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Feature Importance
    st.subheader("📊 Feature Importance")

    importance = pd.DataFrame({
        "Feature": [
            "Sepal Length",
            "Sepal Width",
            "Petal Length",
            "Petal Width"
        ],
        "Importance": model.feature_importances_
    })

    fig = px.bar(
        importance,
        x="Importance",
        y="Feature",
        orientation="h",
        text="Importance",
        title="Random Forest Feature Importance"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Pie Chart
    st.subheader("🌸 Dataset Distribution")

    fig = px.pie(
        df,
        names="class",
        title="Distribution of Iris Species"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.success("✅ The Random Forest model achieved excellent performance on the Iris dataset.")
# ============================================================
# ABOUT
# ============================================================

elif page == "ℹ️ About":

    st.title("ℹ️ About")

    st.markdown("""
### Iris Flower Classification Project

This project predicts Iris flower species using Machine Learning.

### Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib
- Matplotlib
- ucimlrepo

### Machine Learning Algorithm

Random Forest Classifier

### Dataset

UCI Machine Learning Repository - Iris Dataset
""")