import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
from groq import Groq
import os
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

st.set_page_config(page_title="Stock Analyzer", page_icon="📈", layout="wide")

st.title("📈 AI Stock Market Analyzer")
st.subheader("Real-time stock analysis with AI-powered Buy/Sell recommendations")
st.divider()

def get_ai_analysis(data, symbol, company_name):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    current_price = data['Close'].iloc[-1]
    prev_price = data['Close'].iloc[-2]
    price_change = ((current_price - prev_price) / prev_price) * 100
    week_high = data['High'].max()
    week_low = data['Low'].min()
    prompt = "You are an expert stock market analyst. Analyze this stock and provide investment insights in plain text only. No LaTeX or math notation.\n\nStock: " + company_name + " (" + symbol + ")\nCurrent Price: $" + str(round(current_price, 2)) + "\nPrice Change: " + str(round(price_change, 2)) + "%\nPeriod High: $" + str(round(week_high, 2)) + "\nPeriod Low: $" + str(round(week_low, 2)) + "\n\nProvide:\n1. RECOMMENDATION: (BUY/SELL/HOLD)\n2. CONFIDENCE: (High/Medium/Low)\n3. TREND ANALYSIS\n4. KEY RISKS\n5. PRICE TARGET\n6. SUMMARY"
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

popular_stocks = {
    "🇮🇳 Indian Stocks": ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "WIPRO.NS", "ITC.NS"],
    "🇺🇸 US Stocks": ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "NVDA"]
}

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    symbol_input = st.text_input("Enter stock symbol", placeholder="e.g. INFY.NS, TCS.NS, AAPL")
with col2:
    period = st.selectbox("Time Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=2, format_func=lambda x: {"1mo": "1 Month", "3mo": "3 Months", "6mo": "6 Months", "1y": "1 Year", "2y": "2 Years"}[x])
with col3:
    market = st.selectbox("Market", list(popular_stocks.keys()))
    quick_stock = st.selectbox("Quick Pick", popular_stocks[market])

if st.button("📊 Analyze Stock"):
    symbol = symbol_input.strip().upper() if symbol_input else quick_stock
    with st.spinner(f"Fetching live data for {symbol}..."):
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period=period)
            info = ticker.info

            if data.empty:
                st.error("No data found! Please check the stock symbol.")
            else:
                company_name = info.get('longName', symbol)
                current_price = data['Close'].iloc[-1]
                prev_price = data['Close'].iloc[-2]
                price_change = ((current_price - prev_price) / prev_price) * 100
                week_52_high = info.get('fiftyTwoWeekHigh', 0)
                week_52_low = info.get('fiftyTwoWeekLow', 0)
                market_cap = info.get('marketCap', 0)

                st.markdown(f"## {company_name} ({symbol})")
                st.divider()

                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Current Price", f"${current_price:.2f}", f"{price_change:+.2f}%")
                with col2:
                    st.metric("52W High", f"${week_52_high:.2f}")
                with col3:
                    st.metric("52W Low", f"${week_52_low:.2f}")
                with col4:
                    st.metric("Market Cap", f"${market_cap/1e9:.1f}B" if market_cap > 0 else "N/A")

                st.divider()
                st.markdown("### 📊 Price Chart")
                fig = go.Figure()
                fig.add_trace(go.Candlestick(x=data.index, open=data['Open'], high=data['High'], low=data['Low'], close=data['Close'], name=symbol, increasing_line_color='#34d399', decreasing_line_color='#f87171'))
                fig.update_layout(title=company_name + " Price Chart", template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', xaxis_rangeslider_visible=False, height=400)
                st.plotly_chart(fig, use_container_width=True)

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("### 📊 Volume")
                    fig_vol = px.bar(x=data.index, y=data['Volume'], template="plotly_dark", color=data['Volume'], color_continuous_scale=["#f87171", "#fbbf24", "#34d399"])
                    fig_vol.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', showlegend=False, height=300)
                    st.plotly_chart(fig_vol, use_container_width=True)

                with col2:
                    st.markdown("### 📈 Moving Averages")
                    data['MA20'] = data['Close'].rolling(window=20).mean()
                    data['MA50'] = data['Close'].rolling(window=50).mean()
                    fig_ma = go.Figure()
                    fig_ma.add_trace(go.Scatter(x=data.index, y=data['Close'], name='Price', line=dict(color='#60a5fa')))
                    fig_ma.add_trace(go.Scatter(x=data.index, y=data['MA20'], name='MA20', line=dict(color='#34d399', dash='dash')))
                    fig_ma.add_trace(go.Scatter(x=data.index, y=data['MA50'], name='MA50', line=dict(color='#f87171', dash='dash')))
                    fig_ma.update_layout(template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', height=300)
                    st.plotly_chart(fig_ma, use_container_width=True)

                st.divider()
                st.markdown("### 🤖 AI Analysis")
                with st.spinner("AI is analyzing the stock..."):
                    analysis = get_ai_analysis(data, symbol, company_name)

                if "BUY" in analysis.upper():
                    st.success("🟢 BUY SIGNAL")
                elif "SELL" in analysis.upper():
                    st.error("🔴 SELL SIGNAL")
                else:
                    st.warning("🟡 HOLD SIGNAL")

                st.info(analysis)

        except Exception as e:
            st.error(f"Error: {str(e)}")
else:
    st.info("👆 Enter a stock symbol or select from Quick Pick and click Analyze Stock!")