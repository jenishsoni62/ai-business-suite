import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

load_dotenv()

st.set_page_config(page_title="Mutual Fund Analyzer", page_icon="💰", layout="wide")

st.title("💰 AI Mutual Fund Analyzer")
st.subheader("Analyze and compare mutual funds with AI-powered insights")
st.divider()

def get_ai_analysis(fund_data, symbol, fund_name):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    current_price = fund_data['Close'].iloc[-1]
    start_price = fund_data['Close'].iloc[0]
    returns = ((current_price - start_price) / start_price) * 100
    high = fund_data['High'].max()
    low = fund_data['Low'].min()
    prompt = "You are an expert mutual fund analyst. Analyze this fund and provide investment insights in plain text only.\n\nFund: " + fund_name + " (" + symbol + ")\nCurrent NAV: $" + str(round(current_price, 2)) + "\nPeriod Returns: " + str(round(returns, 2)) + "%\nPeriod High: $" + str(round(high, 2)) + "\nPeriod Low: $" + str(round(low, 2)) + "\n\nProvide:\n1. RECOMMENDATION: (BUY/HOLD/SELL)\n2. RISK LEVEL: (High/Medium/Low)\n3. RETURNS ANALYSIS\n4. FUND SUITABILITY: (Who should invest)\n5. KEY RISKS\n6. INVESTMENT SUMMARY"
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

popular_funds = {
    "🇮🇳 Indian ETFs": ["NIFTYBEES.NS", "JUNIORBEES.NS", "BANKBEES.NS", "GOLDBEES.NS", "ITBEES.NS"],
    "🇺🇸 US ETFs": ["SPY", "QQQ", "VTI", "GLD", "VOO", "IVV"],
    "🌍 Global ETFs": ["EEM", "VEA", "ACWI", "EFA", "VWO"]
}

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    symbol_input = st.text_input("Enter Fund/ETF symbol", placeholder="e.g. NIFTYBEES.NS, SPY, QQQ")
with col2:
    period = st.selectbox("Time Period", ["1mo", "3mo", "6mo", "1y", "3y", "5y"], index=3, format_func=lambda x: {"1mo": "1 Month", "3mo": "3 Months", "6mo": "6 Months", "1y": "1 Year", "3y": "3 Years", "5y": "5 Years"}[x])
with col3:
    category = st.selectbox("Category", list(popular_funds.keys()))
    quick_fund = st.selectbox("Popular Funds", popular_funds[category])

if st.button("📊 Analyze Fund"):
    symbol = symbol_input.strip().upper() if symbol_input else quick_fund
    with st.spinner(f"Fetching data for {symbol}..."):
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period=period)
            info = ticker.info

            if data.empty:
                st.error("No data found! Please check the fund symbol.")
            else:
                fund_name = info.get('longName', symbol)
                current_price = data['Close'].iloc[-1]
                start_price = data['Close'].iloc[0]
                returns = ((current_price - start_price) / start_price) * 100
                week_52_high = info.get('fiftyTwoWeekHigh', 0)
                week_52_low = info.get('fiftyTwoWeekLow', 0)
                expense_ratio = info.get('annualReportExpenseRatio', 0)

                st.markdown(f"## {fund_name} ({symbol})")
                st.divider()

                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Current NAV", f"${current_price:.2f}", f"{returns:+.2f}%")
                with col2:
                    st.metric("52W High", f"${week_52_high:.2f}")
                with col3:
                    st.metric("52W Low", f"${week_52_low:.2f}")
                with col4:
                    st.metric("Expense Ratio", f"{expense_ratio*100:.2f}%" if expense_ratio else "N/A")

                st.divider()
                st.markdown("### 📊 NAV History Chart")
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=data.index, y=data['Close'], name="NAV", line=dict(color='#a78bfa', width=2), fill='tozeroy', fillcolor='rgba(167,139,250,0.1)'))
                fig.update_layout(title=fund_name + " NAV History", template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', height=400)
                st.plotly_chart(fig, use_container_width=True)

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("### 📈 Returns Analysis")
                    periods = ["1mo", "3mo", "6mo", "1y"]
                    period_names = ["1 Month", "3 Months", "6 Months", "1 Year"]
                    period_returns = []
                    for p in periods:
                        try:
                            temp_data = ticker.history(period=p)
                            if not temp_data.empty:
                                ret = ((temp_data['Close'].iloc[-1] - temp_data['Close'].iloc[0]) / temp_data['Close'].iloc[0]) * 100
                                period_returns.append(ret)
                            else:
                                period_returns.append(0)
                        except:
                            period_returns.append(0)

                    returns_df = pd.DataFrame({"Period": period_names, "Returns (%)": period_returns})
                    fig_ret = px.bar(returns_df, x="Period", y="Returns (%)", color="Returns (%)", color_continuous_scale=["#f87171", "#fbbf24", "#34d399"], template="plotly_dark")
                    fig_ret.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', height=300)
                    st.plotly_chart(fig_ret, use_container_width=True)

                with col2:
                    st.markdown("### 📊 Volume Trend")
                    fig_vol = px.bar(x=data.index[-30:], y=data['Volume'].iloc[-30:], template="plotly_dark", color=data['Volume'].iloc[-30:], color_continuous_scale=["#60a5fa", "#a78bfa"])
                    fig_vol.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', height=300, showlegend=False)
                    st.plotly_chart(fig_vol, use_container_width=True)

                st.divider()
                st.markdown("### 🤖 AI Fund Analysis")
                with st.spinner("AI is analyzing the fund..."):
                    analysis = get_ai_analysis(data, symbol, fund_name)

                if "BUY" in analysis.upper():
                    st.success("🟢 BUY SIGNAL - Good investment opportunity!")
                elif "SELL" in analysis.upper():
                    st.error("🔴 SELL SIGNAL - Consider exiting this fund!")
                else:
                    st.warning("🟡 HOLD SIGNAL - Maintain current position!")

                st.info(analysis)

        except Exception as e:
            st.error(f"Error: {str(e)}")
else:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("📊 **NAV Analysis**\n\nTrack fund NAV history and trends")
    with col2:
        st.info("📈 **Returns**\n\nCompare returns across different periods")
    with col3:
        st.info("🤖 **AI Insights**\n\nGet AI-powered fund recommendations")
    st.info("👆 Enter a fund symbol or select from popular funds!")