import streamlit as st
import pandas as pd
import plotly.express as px
from groq import Groq
import os
from dotenv import load_dotenv
import json

load_dotenv()

st.set_page_config(page_title="Fraud Detection", page_icon="🔍", layout="wide")

st.title("🔍 AI Fraud Detection System")
st.subheader("Upload transaction data and instantly detect suspicious activities")
st.divider()

def analyze_transactions(df):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": "You are an expert fraud detection analyst. Analyze these transactions and respond ONLY with a JSON array.\n\nTransactions:\n" + df.to_string(index=False) + "\n\nRespond with exactly this format:\n[{\"id\": \"T001\", \"risk_level\": \"High\", \"risk_score\": 85, \"reason\": \"reason here\", \"recommendation\": \"action here\"}]\n\nRisk levels: High (70-100), Medium (40-69), Low (0-39)"}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

def create_sample_data():
    return pd.DataFrame({
        'Transaction_ID': ['T001','T002','T003','T004','T005','T006','T007','T008','T009','T010'],
        'Amount': [150.00,45000.00,23.50,8900.00,12.00,150000.00,450.00,89.99,25000.00,5.50],
        'Merchant': ['Grocery Store','Unknown Merchant','Coffee Shop','Electronics Store','Fast Food','Offshore Account','Restaurant','Online Shopping','Wire Transfer','Convenience Store'],
        'Location': ['Mumbai','Unknown','Mumbai','Delhi','Mumbai','Cayman Islands','Mumbai','Online','Dubai','Mumbai'],
        'Time': ['10:30 AM','3:15 AM','12:45 PM','2:30 PM','8:00 AM','4:45 AM','7:30 PM','11:00 AM','1:15 AM','9:00 AM'],
        'Card_Type': ['Debit','Credit','Debit','Credit','Debit','Credit','Debit','Credit','Credit','Debit'],
        'Status': ['Completed','Pending','Completed','Completed','Completed','Pending','Completed','Completed','Pending','Completed']
    })

col1, col2 = st.columns(2)
with col1:
    uploaded_file = st.file_uploader("Upload CSV or Excel transaction data", type=["csv", "xlsx"])
    if uploaded_file:
        df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file)
        st.success(f"✅ {len(df)} transactions loaded!")
    else:
        st.info("No file uploaded - Using sample data!")
        df = create_sample_data()

with col2:
    st.markdown("### 👁️ Data Preview")
    st.dataframe(df.head(5), use_container_width=True)

st.divider()

if st.button("🔍 SCAN FOR FRAUD"):
    with st.spinner("AI is scanning transactions..."):
        try:
            result_text = analyze_transactions(df)
            result_text = result_text.strip()
            if result_text.startswith("```"):
                result_text = result_text.split("```")[1]
                if result_text.startswith("json"):
                    result_text = result_text[4:]
            results = json.loads(result_text)
            results.sort(key=lambda x: x.get("risk_score", 0), reverse=True)

            high_risk = [r for r in results if r.get("risk_level") == "High"]
            medium_risk = [r for r in results if r.get("risk_level") == "Medium"]
            low_risk = [r for r in results if r.get("risk_level") == "Low"]

            if high_risk:
                st.error(f"🚨 ALERT: {len(high_risk)} HIGH RISK TRANSACTION(S) DETECTED!")

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Scanned", len(results))
            with col2:
                st.metric("High Risk", len(high_risk))
            with col3:
                st.metric("Medium Risk", len(medium_risk))
            with col4:
                st.metric("Low Risk", len(low_risk))

            st.divider()

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### Risk Distribution")
                risk_data = pd.DataFrame({
                    "Risk": ["High Risk", "Medium Risk", "Low Risk"],
                    "Count": [len(high_risk), len(medium_risk), len(low_risk)]
                })
                fig1 = px.pie(risk_data, values="Count", names="Risk", color="Risk", color_discrete_map={"High Risk": "#f87171", "Medium Risk": "#fbbf24", "Low Risk": "#34d399"}, template="plotly_dark", hole=0.4)
                fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig1, use_container_width=True)

            with col2:
                st.markdown("### Risk Scores")
                scores_df = pd.DataFrame([{"Transaction": r.get("id", ""), "Score": r.get("risk_score", 0), "Risk": r.get("risk_level", "")} for r in results])
                fig2 = px.bar(scores_df, x="Transaction", y="Score", color="Risk", color_discrete_map={"High": "#f87171", "Medium": "#fbbf24", "Low": "#34d399"}, template="plotly_dark")
                fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig2, use_container_width=True)

            st.divider()
            st.markdown("### 🚨 Transaction Analysis")

            for r in results:
                risk = r.get("risk_level", "Low")
                score = r.get("risk_score", 0)
                msg = f"**{r.get('id')}** | Score: {score}/100 | {r.get('reason')} | Action: {r.get('recommendation')}"
                if risk == "High":
                    st.error("🔴 " + msg)
                elif risk == "Medium":
                    st.warning("🟡 " + msg)
                else:
                    st.success("🟢 " + msg)

        except Exception as e:
            st.error(f"Error: {str(e)}")
else:
    st.info("👆 Click SCAN FOR FRAUD to analyze transactions!")