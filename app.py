import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from analysis1 import analyze_dataset, answer_question
from visualization import generate_bar_chart,generate_pie_chart
from ai_helper import get_ai_explanation

st.set_page_config(
    page_title="AI Data Analysis Assistant",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Data Analysis Assistant")
st.write("Upload a CSV file...")

with st.sidebar:
    st.header("Upload Data csv")
    upload_file = st.file_uploader('choose a csv file', type='csv')

    if upload_file is not None:
        df = pd.read_csv(upload_file, encoding='latin1')
        df.columns = df.columns.str.strip().str.lower()
        st.subheader("Dataset Preview")
        st.write(df.head(5))
        st.success('Data Loaded successfully')

        st.subheader("🔗 Map Your Columns")
        st.write("Tell us which column represents each field:")
        col1, col2, col3,col4 = st.columns(4)
        with col1:
            sales_col = st.selectbox("Sales Column", df.columns, key="sales_key")
        with col2:
            category_col = st.selectbox("Category Column", df.columns, key="category_key")
        with col3:
            quantity_col = st.selectbox("Quantity Column", df.columns, key="quantity_key")
        with col4:
            city_col = st.selectbox("City column ",df.columns,key = 'city_key')
        df = df.rename(columns={
            sales_col: 'sales',
            category_col: 'category',
            quantity_col: 'quantity',
            city_col : 'city_'
        })
    else:
        st.info("Please Upload a Csv file")
        st.stop()

try:
    summary = analyze_dataset(df)
except Exception as e:
    st.error(f'Could not analyze data {e}')
    st.stop()

tab1, tab2, tab3, tab4 = st.tabs(["📋 Overview", "💬 Ask Questions", "📈 Charts", "🤖 AI Insights"])

with tab1:
    st.subheader("Dataset Information")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Rows", df.shape[0])
    with col2:
        st.metric("Total Columns", df.shape[1])
    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())
    
    st.subheader("Key Statistics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Top Category", summary['Top_sales_category'])
    with col2:
        st.metric("Average Sales", f"${summary['avg_sales']:.2f}")
    with col3:
        st.metric("Maximum Sales", f"${summary['max_sales']:.2f}")

with tab2:
    st.subheader("Ask a Question")
    user_question = st.text_input("Ask any question about the data:")
    if st.button("Get Answer"):
        answer = answer_question(user_question, summary)
        st.write("**Answer:**", answer)

with tab3:
    st.subheader("Visualizations")
    chart_type = st.selectbox('Choose a chart type:', [
        'Bar chart - Sales by Category', 'Pie chart - Top Categories by Sales'
    ])
    col1, col2 = st.columns([2, 1])
    with col1:
        if st.button("Generate Chart"):
            if chart_type == 'Bar chart - Sales by Category':
                chart = generate_bar_chart(df, save_path='charts/category.sales.png')
                chart_path = ('charts/category.sales.png')
                st.pyplot(chart)
            elif chart_type == 'Pie chart - Top Categories by Sales':
                pie = generate_pie_chart(df)
                chart_path = 'charts/pie_chart.png'
                st.pyplot(pie)
    
            with open(chart_path,'rb')as file:
                st.download_button(
                    label = 'Download_chart',
                    file_name = 'chart.png',
                    data = file,
                    mime = 'image/png'

                )






with tab4:
    st.subheader("AI-Generated Explanation")
    if st.button("Generate Explanation"):
        with st.spinner("Generating explanation..."):
            explanation = get_ai_explanation(summary)
        st.write(explanation)