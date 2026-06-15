import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import yfinance as yf
import plotly.express as px
import pandas as pd

load_dotenv()

st.set_page_config(page_title="Portfolio Optimizer", page_icon="💼", layout="wide")

st.title("💼 AI Portfolio Optimizer")
st.subheader("Build and optimize your investment portfolio with AI")
st.divider()

def get_portfolio_analysis(portfolio_data, total_value):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    portfolio_text = "\n".join([f"{item['symbol']}: {item['allocation']}% (Value: ${item['value']:.2f}, Return: {item['return']:.2f}%)" for item in portfolio_data])
    prompt = "You are an expert portfolio manager. Analyze this investment portfolio in plain text only.\n\nTotal Value: $" + str(round(total_value, 2)) + "\n\nHoldings:\n" + portfolio_text + "\n\nProvide:\n1. PORTFOLIO HEALTH\n2. DIVERSIFICATION ANALYSIS\n3. RISK ASSESSMENT\n4. TOP PERFORMING ASSETS\n5. REBALANCING RECOMMENDATIONS\n6. OVERALL SCORE (out of 10)"
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

if 'portfolio' not in st.session_state:
    st.session_state.portfolio = []

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("### ➕ Add Stock/Fund")
    symbol = st.text_input("Symbol", placeholder="e.g. RELIANCE.NS, AAPL")
    shares = st.number_input("Number of Shares", min_value=1, value=10)

    if st.button("Add to Portfolio"):
        if symbol:
            with st.spinner(f"Fetching {symbol} data..."):
                try:
                    ticker = yf.Ticker(symbol.upper())
                    data = ticker.history(period="1y")
                    info = ticker.info
                    if not data.empty:
                        current_price = data['Close'].iloc[-1]
                        start_price = data['Close'].iloc[0]
                        returns = ((current_price - start_price) / start_price) * 100
                        value = current_price * shares
                        name = info.get('longName', symbol.upper())
                        st.session_state.portfolio.append({
                            'symbol': symbol.upper(),
                            'name': name,
                            'shares': shares,
                            'price': current_price,
                            'value': value,
                            'return': returns
                        })
                        st.success(f"✅ Added {symbol.upper()}!")
                    else:
                        st.error("Symbol not found!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    st.divider()
    st.markdown("### 📊 Quick Add")
    quick_stocks = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "AAPL", "GOOGL", "MSFT", "TSLA"]
    for stock in quick_stocks:
        if st.button(f"+ {stock}", key=f"quick_{stock}"):
            with st.spinner(f"Adding {stock}..."):
                try:
                    ticker = yf.Ticker(stock)
                    data = ticker.history(period="1y")
                    info = ticker.info
                    if not data.empty:
                        current_price = data['Close'].iloc[-1]
                        start_price = data['Close'].iloc[0]
                        returns = ((current_price - start_price) / start_price) * 100
                        value = current_price * 10
                        name = info.get('longName', stock)
                        st.session_state.portfolio.append({
                            'symbol': stock,
                            'name': name,
                            'shares': 10,
                            'price': current_price,
                            'value': value,
                            'return': returns
                        })
                        st.success(f"✅ Added {stock}!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    if st.button("🗑️ Clear Portfolio"):
        st.session_state.portfolio = []
        st.success("Portfolio cleared!")

with col2:
    if st.session_state.portfolio:
        total_value = sum(item['value'] for item in st.session_state.portfolio)
        total_return = sum(item['return'] for item in st.session_state.portfolio) / len(st.session_state.portfolio)

        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("Total Value", f"${total_value:,.2f}")
        with col_b:
            st.metric("Holdings", len(st.session_state.portfolio))
        with col_c:
            st.metric("Avg Return", f"{total_return:.2f}%")

        st.divider()

        portfolio_df = pd.DataFrame(st.session_state.portfolio)
        portfolio_df['allocation'] = (portfolio_df['value'] / total_value * 100).round(2)

        st.markdown("### 📋 Portfolio Holdings")
        display_df = portfolio_df[['symbol', 'name', 'shares', 'price', 'value', 'return', 'allocation']].copy()
        display_df.columns = ['Symbol', 'Name', 'Shares', 'Price', 'Value', 'Return %', 'Allocation %']
        st.dataframe(display_df, use_container_width=True)

        st.divider()

        col_chart1, col_chart2 = st.columns(2)
        with col_chart1:
            st.markdown("### 🥧 Allocation")
            fig1 = px.pie(portfolio_df, values='value', names='symbol', title="Portfolio Allocation", template="plotly_dark", hole=0.4)
            fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig1, use_container_width=True)

        with col_chart2:
            st.markdown("### 📊 Returns")
            fig2 = px.bar(portfolio_df, x='symbol', y='return', color='return', color_continuous_scale=["#f87171", "#fbbf24", "#34d399"], title="1-Year Returns (%)", template="plotly_dark")
            fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig2, use_container_width=True)

        st.divider()
        st.markdown("### 🤖 AI Portfolio Analysis")

        if st.button("🚀 Optimize My Portfolio"):
            with st.spinner("🧠 AI is analyzing your portfolio..."):
                portfolio_data = portfolio_df.to_dict('records')
                analysis = get_portfolio_analysis(portfolio_data, total_value)
            st.info(analysis)

    else:
        st.info("👈 Add stocks from the left panel to build your portfolio!")
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.info("📊 **Track Holdings**\n\nAdd stocks and funds to track")
        with col_b:
            st.info("📈 **Visual Analytics**\n\nAllocation charts and returns")
        with col_c:
            st.info("🤖 **AI Optimization**\n\nGet AI portfolio recommendations")