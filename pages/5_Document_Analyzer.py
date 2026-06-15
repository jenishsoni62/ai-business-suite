import streamlit as st
import pymupdf
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Document Analyzer", page_icon="📄", layout="wide")

st.title("📄 AI Document Analyzer")
st.subheader("Upload any PDF document and get instant AI-powered insights")
st.divider()

def extract_text_from_pdf(pdf_file):
    doc = pymupdf.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def analyze_document(text, analysis_type):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    prompts = {
        "Summary": "Provide a comprehensive summary of this document in plain text. Include main topics, key points, and conclusions.",
        "Business Report": "You are a business analyst. Analyze this document and provide:\n1. Executive Summary\n2. Key Financial Highlights\n3. Important Business Insights\n4. Risks and Challenges\n5. Overall Assessment",
        "Legal Document": "You are a legal expert. Analyze this document and provide:\n1. Document Type\n2. Key Terms and Conditions\n3. Important Clauses\n4. Potential Risks\n5. Summary of Obligations",
        "Research Paper": "You are a research analyst. Analyze this document and provide:\n1. Research Objective\n2. Methodology\n3. Key Findings\n4. Conclusions\n5. Limitations",
        "Financial Report": "You are a financial analyst. Analyze this document and provide:\n1. Financial Overview\n2. Revenue and Profit Analysis\n3. Key Financial Ratios\n4. Growth Trends\n5. Investment Outlook"
    }

    prompt = prompts.get(analysis_type, prompts["Summary"])
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt + "\n\nDocument:\n" + text[:5000] + "\n\nBe specific and concise. Use plain text only."}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

def answer_question(text, question):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": "Based on this document, answer this question in plain text:\n\nQuestion: " + question + "\n\nDocument:\n" + text[:5000] + "\n\nIf the answer is not in the document, say so clearly."}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

uploaded_file = st.file_uploader("📁 Upload PDF Document", type=["pdf"])

if uploaded_file:
    with st.spinner("Reading document..."):
        text = extract_text_from_pdf(uploaded_file)

    st.success(f"✅ Document loaded! {len(text)} characters extracted.")
    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📋 Document Preview")
        st.text_area("Document content (first 1000 chars)", text[:1000], height=200)

    with col2:
        st.markdown("### 🔍 Analysis Type")
        analysis_type = st.selectbox("Select analysis type", ["Summary", "Business Report", "Legal Document", "Research Paper", "Financial Report"])
        if st.button("🚀 Analyze Document"):
            with st.spinner("AI is analyzing the document..."):
                analysis = analyze_document(text, analysis_type)
            st.divider()
            st.markdown("### 📊 Analysis Results")
            st.info(analysis)

    st.divider()
    st.markdown("### 💬 Ask Questions About the Document")
    question = st.text_input("Ask anything about this document...", placeholder="What are the key findings? What is the revenue?")
    if st.button("🤖 Get Answer"):
        if question:
            with st.spinner("Finding answer..."):
                answer = answer_question(text, question)
            st.success("**Answer:** " + answer)
        else:
            st.warning("Please enter a question!")

else:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("📄 **PDF Upload**\n\nUpload any PDF document")
    with col2:
        st.info("🔍 **Smart Analysis**\n\nBusiness, Legal, Financial analysis")
    with col3:
        st.info("💬 **Q&A**\n\nAsk questions about your document")
    st.info("👆 Upload a PDF document to get started!")