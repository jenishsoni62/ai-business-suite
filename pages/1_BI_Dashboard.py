import streamlit as st
import pandas as pd
import plotly.express as px
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="BI Dashboard", page_icon="📊", layout="wide")

st.title("📊 Business Intelligence Dashboard")
st.subheader("Upload your business data and get AI-powered insights instantly")
st.divider()

def get_ai_insights(df_summary):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    chat_completion = client.chat.completions.create(
        messages=[{
            "role": "user",
            "content": "You are a senior business intelligence analyst. Do NOT use LaTeX or math notation. Write all numbers normally.\n\nAnalyze this business data and provide:\n1. Key Trends\n2. Critical Issues\n3. Top 3 Recommendations\n4. Growth Opportunities\n5. Risks to Watch\n\nData:\n" + df_summary + "\n\nBe specific and actionable."
        }],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

uploaded_file = st.file_uploader("📁 Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file)
    st.success(f"✅ {len(df)} rows and {len(df.columns)} columns loaded!")
    st.divider()

    st.markdown("### 📋 Data Preview")
    st.dataframe(df.head(10), use_container_width=True)
    st.divider()

    numeric_cols = df.select_dtypes(include='number').columns.tolist()

    if numeric_cols:
        st.markdown("### 📊 Key Metrics")
        cols = st.columns(min(len(numeric_cols), 4))
        for i, col in enumerate(numeric_cols[:4]):
            with cols[i]:
                st.metric(label=col, value=f"{df[col].sum():,.0f}", delta=f"Avg: {df[col].mean():,.1f}")

        st.divider()
        st.markdown("### 📈 Visualizations")

        col1, col2 = st.columns(2)
        with col1:
            selected_col = st.selectbox("Distribution Analysis", numeric_cols)
            fig1 = px.histogram(df, x=selected_col, title="Distribution of " + selected_col, color_discrete_sequence=["#a78bfa"], template="plotly_dark")
            st.plotly_chart(fig1, use_container_width=True)

        with col2:
            if len(numeric_cols) >= 2:
                x_col = st.selectbox("X Axis", numeric_cols, index=0)
                y_col = st.selectbox("Y Axis", numeric_cols, index=1)
                fig2 = px.scatter(df, x=x_col, y=y_col, title=x_col + " vs " + y_col, color_discrete_sequence=["#60a5fa"], template="plotly_dark")
                st.plotly_chart(fig2, use_container_width=True)

        if len(numeric_cols) >= 2:
            st.markdown("### 🔥 Correlation Heatmap")
            corr = df[numeric_cols].corr()
            fig3 = px.imshow(corr, color_continuous_scale="Purples", title="Correlation Matrix", template="plotly_dark")
            st.plotly_chart(fig3, use_container_width=True)

    st.divider()
    st.markdown("### 🤖 AI Insights")

    if st.button("🚀 Generate AI Insights"):
        with st.spinner("🧠 Analyzing your data..."):
            summary = "Shape: " + str(df.shape) + "\nColumns: " + str(list(df.columns)) + "\nStats:\n" + df.describe().to_string()
            insights = get_ai_insights(summary)
        st.info(insights)

else:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("📄 **Data Upload**\n\nCSV and Excel files supported")
    with col2:
        st.info("📊 **Auto Charts**\n\nAutomatic KPI metrics and visualizations")
    with col3:
        st.info("🤖 **AI Insights**\n\nPowered by Llama 3.3 AI")