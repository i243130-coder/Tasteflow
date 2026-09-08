import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Page setup ---
st.set_page_config(
    page_title="EDA Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Exploratory Data Analysis Interface")

# --- Sidebar: file upload ---
st.sidebar.header("Dataset Controls")
uploaded_file = st.sidebar.file_uploader("Upload CSV File for Analysis", type=["csv"])

# --- Everything below only runs once a file is uploaded ---
if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview & Metadata")

    st.write("**First 5 Rows:**")
    st.dataframe(df.head())

    st.write(f"**Shape:** {df.shape}")

    st.write("**Column Data Types:**")
    st.dataframe(df.dtypes.astype(str).rename("Data Type"))

    st.write("**Missing Values per Column:**")
    missing = pd.DataFrame({
        "Missing Count": df.isnull().sum(),
        "Missing %": (df.isnull().sum() / len(df) * 100).round(2)
    })
    st.dataframe(missing)

    st.write("**Basic Numerical Statistics:**")
    st.dataframe(df.describe())

    # --- Sidebar: pick a column ---
    st.sidebar.header("Attribute Selection")
    column = st.sidebar.selectbox("Select Attribute for Visualization", df.columns)

    # --- Decide if the column is numeric or categorical ---
    column_type = "Numerical" if pd.api.types.is_numeric_dtype(df[column]) else "Categorical"

    st.subheader("Visualization")

    if column_type == "Numerical":
        fig, ax = plt.subplots()
        sns.histplot(df[column].dropna(), kde=True, ax=ax)
        ax.set_title(f"Histogram of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")
        st.pyplot(fig)
    else:
        fig, ax = plt.subplots()
        df[column].value_counts().plot(kind="bar", ax=ax)
        ax.set_title(f"Bar Chart of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Count")
        st.pyplot(fig)

else:
    st.info("Please upload a CSV file to start EDA.")