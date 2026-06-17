import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff

# Page Config
st.set_page_config(
    page_title="Smart Dataset Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Dataset Analyzer & Visualizer")
st.markdown("Upload any CSV dataset and perform Exploratory Data Analysis (EDA).")

# Sidebar
st.sidebar.header("⚙️ Controls")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    # Load Dataset
    df = pd.read_csv(uploaded_file)

    st.success("Dataset Uploaded Successfully!")

    # Dataset Overview
    st.header("📁 Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", int(df.isnull().sum().sum()))

    st.subheader("Preview")
    st.dataframe(df.head())

    # Column Information
    st.header("📋 Column Information")

    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum()
    })

    st.dataframe(info_df)

    # Missing Values
    st.header("❗ Missing Value Analysis")

    missing_values = df.isnull().sum()

    missing_df = pd.DataFrame({
        "Column": missing_values.index,
        "Missing Values": missing_values.values
    })

    fig_missing = px.bar(
        missing_df,
        x="Column",
        y="Missing Values",
        title="Missing Values by Column"
    )

    st.plotly_chart(fig_missing, use_container_width=True)

    # Statistics
    st.header("📈 Statistical Summary")

    try:
        st.dataframe(df.describe())
    except:
        st.warning("No numerical columns available.")

    # Numeric Columns
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

    if len(numeric_cols) > 0:

        # Correlation Heatmap
        st.header("🔥 Correlation Heatmap")

        corr = df[numeric_cols].corr()

        heatmap = ff.create_annotated_heatmap(
            z=corr.values,
            x=list(corr.columns),
            y=list(corr.index),
            annotation_text=round(corr, 2).values,
            showscale=True
        )

        st.plotly_chart(heatmap, use_container_width=True)

        # Histogram
        st.header("📊 Histogram")

        hist_col = st.selectbox(
            "Select Column",
            numeric_cols,
            key="hist"
        )

        fig_hist = px.histogram(
            df,
            x=hist_col,
            title=f"Distribution of {hist_col}"
        )

        st.plotly_chart(fig_hist, use_container_width=True)

        # Scatter Plot
        st.header("🎯 Scatter Plot")

        x_axis = st.selectbox(
            "X-Axis",
            numeric_cols,
            key="scatter_x"
        )

        y_axis = st.selectbox(
            "Y-Axis",
            numeric_cols,
            key="scatter_y"
        )

        fig_scatter = px.scatter(
            df,
            x=x_axis,
            y=y_axis,
            title=f"{x_axis} vs {y_axis}"
        )

        st.plotly_chart(fig_scatter, use_container_width=True)

        # Box Plot
        st.header("📦 Box Plot")

        box_col = st.selectbox(
            "Select Column for Box Plot",
            numeric_cols,
            key="box"
        )

        fig_box = px.box(
            df,
            y=box_col,
            title=f"Box Plot of {box_col}"
        )

        st.plotly_chart(fig_box, use_container_width=True)

    # Categorical Columns
    cat_cols = df.select_dtypes(include=["object"]).columns.tolist()

    if len(cat_cols) > 0:

        st.header("📉 Bar Chart")

        cat_col = st.selectbox(
            "Select Categorical Column",
            cat_cols
        )

        counts = df[cat_col].value_counts().reset_index()
        counts.columns = [cat_col, "Count"]

        fig_bar = px.bar(
            counts,
            x=cat_col,
            y="Count",
            title=f"Frequency of {cat_col}"
        )

        st.plotly_chart(fig_bar, use_container_width=True)

    # Download Section
    st.header("⬇️ Download Results")

    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download Dataset",
        data=csv,
        file_name="processed_dataset.csv",
        mime="text/csv"
    )

    report = f"""
SMART DATASET ANALYZER REPORT

Dataset Shape:
Rows: {df.shape[0]}
Columns: {df.shape[1]}

Column Information:
{info_df.to_string()}

Missing Values:
{df.isnull().sum().to_string()}

Statistical Summary:
{df.describe().to_string() if len(numeric_cols) > 0 else 'No Numerical Columns'}
"""

    st.download_button(
        label="📄 Download Analysis Report",
        data=report,
        file_name="analysis_report.txt",
        mime="text/plain"
    )

else:
    st.info("👈 Upload a CSV file from the sidebar to begin analysis.")