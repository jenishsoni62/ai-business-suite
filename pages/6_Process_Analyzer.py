import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Process Analyzer", page_icon="⚙️", layout="wide")

st.title("⚙️ AI Business Process Analyzer")
st.subheader("Describe your business process and get AI-powered optimization insights")
st.divider()

def analyze_process(process_description):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": "You are a business process expert. Analyze this business process and provide in plain text:\n\n1. Process Overview\n2. Key Bottlenecks\n3. Automation Opportunities\n4. Step by Step Improvements\n5. Estimated Time/Cost Savings\n6. Overall Efficiency Score (out of 10)\n\nBusiness Process:\n" + process_description + "\n\nBe specific and actionable."}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📋 Describe Your Process")
    process_input = st.text_area(
        "Enter your business process here...",
        height=250,
        placeholder="Example: Our invoice approval process starts when a vendor submits an invoice. It goes through 3 managers for approval, then finance team verifies it, then payment is processed. This takes about 7 days..."
    )

    examples = {
        "Invoice Approval": "Our invoice approval process starts when a vendor submits an invoice. It goes through 3 managers for approval, then finance team verifies it, then payment is processed. This takes about 7 days.",
        "Employee Onboarding": "When a new employee joins, HR sends them forms to fill, IT sets up their laptop, manager gives orientation, and training takes 2 weeks. The whole process takes 3 weeks.",
        "Customer Support": "Customer raises a ticket, support agent responds in 24 hours, escalates to technical team if needed, resolution takes 3-5 days, customer gets feedback form.",
        "Purchase Order": "Department raises purchase request, manager approves, procurement team gets 3 quotes, CFO approves if above 50000, vendor selected, order placed. Takes 2 weeks."
    }

    st.markdown("### 💡 Quick Examples")
    selected_example = st.selectbox("Load an example", ["Select an example..."] + list(examples.keys()))
    if selected_example != "Select an example...":
        process_input = examples[selected_example]
        st.text_area("Selected example", process_input, height=100)

with col2:
    st.markdown("### 🎯 What You'll Get")
    st.info("📊 **Process Overview** - Clear understanding of your current process")
    st.info("🚨 **Bottlenecks** - Identify where delays and inefficiencies occur")
    st.info("🤖 **Automation** - Discover what can be automated")
    st.info("📈 **Improvements** - Step by step optimization plan")
    st.info("💰 **Savings** - Estimated time and cost savings")
    st.info("⭐ **Score** - Efficiency score out of 10")

st.divider()

if st.button("🚀 Analyze Process"):
    if process_input and process_input != "Select an example...":
        with st.spinner("🧠 AI is analyzing your business process..."):
            result = analyze_process(process_input)
        st.success("✅ Analysis Complete!")
        st.divider()
        st.markdown("### 📊 Process Analysis Results")
        st.info(result)
    else:
        st.warning("Please describe your business process first!")
else:
    st.markdown("### 🏭 Example Use Cases")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("🧾 **Invoice Processing**\n\nAnalyze and optimize your invoice approval workflow")
    with col2:
        st.info("👤 **HR Onboarding**\n\nStreamline employee onboarding process")
    with col3:
        st.info("🛒 **Procurement**\n\nOptimize purchase order and vendor management")