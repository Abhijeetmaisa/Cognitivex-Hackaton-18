import streamlit as st
import requests
import json
import base64
from typing import Dict, List
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configure Streamlit page
st.set_page_config(
    page_title="Personal Finance Chatbot",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
def set_background():
    """Set custom background and styling"""
    st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .white-box {
        background: rgba(255, 255, 255, 0.95);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin: 10px 0;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        margin: 5px;
    }
    
    .insight-section {
        background: rgba(103, 126, 234, 0.1);
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 10px 0;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: bold;
    }
    
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
    }
    
    .stTextArea > div > div > textarea {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
    }
    
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

def container_wrapper(func):
    """Decorator to wrap content in styled container"""
    def wrapper(*args, **kwargs):
        st.markdown('<div class="white-box">', unsafe_allow_html=True)
        result = func(*args, **kwargs)
        st.markdown('</div>', unsafe_allow_html=True)
        return result
    return wrapper

# API Configuration
API_BASE_URL = "http://127.0.0.1:8000/api"

def call_api(endpoint: str, data: Dict) -> Dict:
    """Make API call to FastAPI backend"""
    try:
        response = requests.post(f"{API_BASE_URL}/{endpoint}", json=data)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"API Error: {str(e)}")
        return {"response": "Sorry, I couldn't connect to the AI service. Please try again.", "success": False}

def main():
    """Main Streamlit application"""
    set_background()
    
    # Initialize session state
    if 'page' not in st.session_state:
        st.session_state.page = 'home'
    
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 20px;">
        <h1 style="color: #667eea; font-size: 3em; margin-bottom: 10px;">🧠 Personal Finance Chatbot</h1>
        <p style="color: #666; font-size: 1.2em;">Intelligent Guidance for Savings, Taxes, and Investments</p>
        <p style="color: #888;">Powered by IBM Granite AI</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    if st.session_state.page == 'home':
        show_home_page()
    elif st.session_state.page == 'nlu':
        show_nlu_page()
    elif st.session_state.page == 'generate':
        show_generate_page()
    elif st.session_state.page == 'budget-summary':
        show_budget_summary_page()
    elif st.session_state.page == 'spending-insights':
        show_spending_insights_page()
    elif st.session_state.page == 'spending-forecast':
        show_spending_forecast_page()

@container_wrapper
def show_home_page():
    """Display home page with navigation options"""
    st.markdown("### Welcome to Your Personal Finance Assistant")
    st.markdown("Choose from the following features to get started:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💬 Financial Q&A", key="qa_btn"):
            st.session_state.page = 'generate'
            st.rerun()
        st.markdown("Ask questions about budgeting, saving, and investments")
        
        if st.button("📊 Budget Summary", key="budget_btn"):
            st.session_state.page = 'budget-summary'
            st.rerun()
        st.markdown("Get detailed analysis of your monthly budget")
    
    with col2:
        if st.button("🔍 Spending Insights", key="insights_btn"):
            st.session_state.page = 'spending-insights'
            st.rerun()
        st.markdown("Analyze spending patterns and get behavioral insights")
        
        if st.button("📈 Spending Forecast", key="forecast_btn"):
            st.session_state.page = 'spending-forecast'
            st.rerun()
        st.markdown("Predict future spending trends and patterns")
    
    with col3:
        if st.button("🧠 NLU Analysis", key="nlu_btn"):
            st.session_state.page = 'nlu'
            st.rerun()
        st.markdown("Natural Language Understanding analysis")
        
        st.markdown("### 🎯 Key Features")
        st.markdown("""
        - **Personalized Advice**: Tailored for students and professionals
        - **Budget Analysis**: Comprehensive financial breakdowns
        - **Spending Insights**: Behavioral analysis and recommendations
        - **Trend Forecasting**: Predict future spending patterns
        - **Goal Tracking**: Monitor progress toward financial objectives
        """)

@container_wrapper
def show_nlu_page():
    """NLU Analysis page"""
    st.markdown("### 🧠 Natural Language Understanding Analysis")
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    st.markdown("Enter text to analyze sentiment, keywords, and entities:")
    
    text_input = st.text_area("Enter your financial question or concern:", 
                             placeholder="e.g., I'm worried about my spending this month...")
    
    if st.button("Analyze Text") and text_input:
        with st.spinner("Analyzing text..."):
            # Note: This would require NLU integration
            st.info("NLU Analysis feature requires IBM Watson NLU integration. Please configure your Watson NLU credentials.")
            
            # Placeholder response
            st.markdown("#### Analysis Results:")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown('<div class="metric-card"><h4>Sentiment</h4><p>Neutral</p></div>', unsafe_allow_html=True)
            
            with col2:
                st.markdown('<div class="metric-card"><h4>Keywords</h4><p>spending, money, month</p></div>', unsafe_allow_html=True)
            
            with col3:
                st.markdown('<div class="metric-card"><h4>Entities</h4><p>Financial terms detected</p></div>', unsafe_allow_html=True)

@container_wrapper
def show_generate_page():
    """Q&A Generation page"""
    st.markdown("### 💬 Financial Q&A Assistant")
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    # Persona selection
    persona = st.selectbox("Select your profile:", 
                          ["student", "professional"],
                          format_func=lambda x: "Student - Simple budgeting tips" if x == "student" else "Professional - Advanced strategies")
    
    # Question input
    question = st.text_area("Ask your financial question:", 
                           placeholder="e.g., How can I save money while paying off student loans?",
                           height=100)
    
    if st.button("Get Financial Advice") and question:
        with st.spinner("Getting personalized advice..."):
            response = call_api("chat", {"message": question, "persona": persona})
            
            if response.get("success", False):
                st.markdown("#### 💡 Financial Advice:")
                st.markdown(f'<div class="insight-section">{response["response"]}</div>', unsafe_allow_html=True)
            else:
                st.error("Failed to get advice. Please try again.")

@container_wrapper
def show_budget_summary_page():
    """Budget Summary page"""
    st.markdown("### 📊 Budget Analysis")
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    # Persona selection
    persona = st.selectbox("Select your profile:", 
                          ["student", "professional"],
                          format_func=lambda x: "Student" if x == "student" else "Professional")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Income & Savings")
        income = st.number_input("Monthly Income ($)", min_value=0.0, value=5000.0, step=100.0)
        savings_goal = st.number_input("Savings Goal ($)", min_value=0.0, value=1000.0, step=50.0)
    
    with col2:
        st.markdown("#### Monthly Expenses")
        expenses = {}
        expenses['rent'] = st.number_input("Rent/Housing ($)", min_value=0.0, value=1500.0, step=50.0)
        expenses['food'] = st.number_input("Food ($)", min_value=0.0, value=600.0, step=25.0)
        expenses['transportation'] = st.number_input("Transportation ($)", min_value=0.0, value=300.0, step=25.0)
        expenses['entertainment'] = st.number_input("Entertainment ($)", min_value=0.0, value=200.0, step=25.0)
        expenses['utilities'] = st.number_input("Utilities ($)", min_value=0.0, value=150.0, step=25.0)
        expenses['other'] = st.number_input("Other ($)", min_value=0.0, value=250.0, step=25.0)
    
    # Quick metrics
    total_expenses = sum(expenses.values())
    remaining = income - total_expenses
    savings_rate = (savings_goal / income * 100) if income > 0 else 0
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'<div class="metric-card"><h4>Total Expenses</h4><p>${total_expenses:,.0f}</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><h4>Remaining</h4><p>${remaining:,.0f}</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="metric-card"><h4>Savings Rate</h4><p>{savings_rate:.1f}%</p></div>', unsafe_allow_html=True)
    with col4:
        surplus_color = "green" if remaining >= savings_goal else "red"
        st.markdown(f'<div class="metric-card" style="background: {surplus_color};"><h4>Goal Status</h4><p>{"✓ Achievable" if remaining >= savings_goal else "✗ Shortfall"}</p></div>', unsafe_allow_html=True)
    
    # Expense breakdown chart
    if total_expenses > 0:
        fig = px.pie(values=list(expenses.values()), names=list(expenses.keys()), 
                     title="Expense Breakdown")
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    
    if st.button("Generate Budget Analysis"):
        with st.spinner("Analyzing your budget..."):
            response = call_api("budget-analysis", {
                "income": income,
                "expenses": expenses,
                "savings_goal": savings_goal,
                "persona": persona
            })
            
            if response.get("success", False):
                st.markdown("#### 📋 Budget Analysis Report:")
                st.markdown(f'<div class="insight-section">{response["response"]}</div>', unsafe_allow_html=True)
            else:
                st.error("Failed to generate budget analysis. Please try again.")

@container_wrapper
def show_spending_insights_page():
    """Spending Insights page"""
    st.markdown("### 🔍 Spending Insights & Behavioral Analysis")
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    # Persona selection
    persona = st.selectbox("Select your profile:", 
                          ["student", "professional"],
                          format_func=lambda x: "Student" if x == "student" else "Professional")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Income")
        income = st.number_input("Monthly Income ($)", min_value=0.0, value=5000.0, step=100.0, key="insights_income")
        
        st.markdown("#### Monthly Expenses")
        expenses = {}
        expenses['housing'] = st.number_input("Housing ($)", min_value=0.0, value=1500.0, step=50.0)
        expenses['food'] = st.number_input("Food ($)", min_value=0.0, value=600.0, step=25.0)
        expenses['transportation'] = st.number_input("Transportation ($)", min_value=0.0, value=300.0, step=25.0)
        expenses['entertainment'] = st.number_input("Entertainment ($)", min_value=0.0, value=200.0, step=25.0)
    
    with col2:
        st.markdown("#### Additional Expenses")
        expenses['utilities'] = st.number_input("Utilities ($)", min_value=0.0, value=150.0, step=25.0, key="insights_utilities")
        expenses['healthcare'] = st.number_input("Healthcare ($)", min_value=0.0, value=200.0, step=25.0)
        expenses['shopping'] = st.number_input("Shopping ($)", min_value=0.0, value=300.0, step=25.0)
        expenses['other'] = st.number_input("Other ($)", min_value=0.0, value=250.0, step=25.0, key="insights_other")
        
        st.markdown("#### Financial Goals")
        num_goals = st.number_input("Number of goals", min_value=0, max_value=5, value=1)
        
        goals = []
        for i in range(num_goals):
            st.markdown(f"**Goal {i+1}:**")
            goal_name = st.text_input(f"Goal name", key=f"goal_name_{i}", placeholder="e.g., Emergency Fund")
            goal_amount = st.number_input(f"Amount ($)", min_value=0.0, key=f"goal_amount_{i}", step=100.0)
            goal_months = st.number_input(f"Months to achieve", min_value=1, max_value=120, value=12, key=f"goal_months_{i}")
            
            if goal_name and goal_amount > 0:
                goals.append({
                    "name": goal_name,
                    "amount": goal_amount,
                    "deadline_months": goal_months
                })
    
    if st.button("Generate Spending Insights"):
        with st.spinner("Analyzing spending patterns..."):
            response = call_api("spending-insights", {
                "monthly_expenses": expenses,
                "income": income,
                "goals": goals,
                "persona": persona
            })
            
            if response.get("success", False):
                st.markdown("#### 📊 Spending Insights Report:")
                st.markdown(f'<div class="insight-section">{response["response"]}</div>', unsafe_allow_html=True)
            else:
                st.error("Failed to generate spending insights. Please try again.")

@container_wrapper
def show_spending_forecast_page():
    """Spending Forecast page"""
    st.markdown("### 📈 Spending Forecast & Trend Analysis")
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    # Persona selection
    persona = st.selectbox("Select your profile:", 
                          ["student", "professional"],
                          format_func=lambda x: "Student" if x == "student" else "Professional")
    
    st.markdown("#### Enter your last 3 months of spending data:")
    
    categories = ['housing', 'food', 'transportation', 'entertainment', 'utilities', 'other']
    monthly_data = []
    
    for month in range(3):
        st.markdown(f"**Month {month + 1} (most recent = Month 3):**")
        cols = st.columns(3)
        month_expenses = {}
        
        for i, category in enumerate(categories):
            with cols[i % 3]:
                month_expenses[category] = st.number_input(
                    f"{category.title()} ($)", 
                    min_value=0.0, 
                    value=0.0, 
                    step=25.0,
                    key=f"month_{month}_{category}"
                )
        
        monthly_data.append(month_expenses)
    
    # Show trend visualization if data is available
    if any(sum(month.values()) > 0 for month in monthly_data):
        df_data = []
        for i, month in enumerate(monthly_data):
            for category, amount in month.items():
                df_data.append({
                    'Month': f'Month {i+1}',
                    'Category': category.title(),
                    'Amount': amount
                })
        
        df = pd.DataFrame(df_data)
        
        if not df.empty and df['Amount'].sum() > 0:
            fig = px.line(df, x='Month', y='Amount', color='Category', 
                         title='Spending Trends Over Last 3 Months')
            st.plotly_chart(fig, use_container_width=True)
    
    if st.button("Generate Spending Forecast"):
        with st.spinner("Generating forecast and trend analysis..."):
            response = call_api("spending-forecast", {
                "monthly_spending": monthly_data,
                "categories": categories,
                "persona": persona
            })
            
            if response.get("success", False):
                st.markdown("#### 🔮 Spending Forecast Report:")
                st.markdown(f'<div class="insight-section">{response["response"]}</div>', unsafe_allow_html=True)
            else:
                st.error("Failed to generate spending forecast. Please try again.")

if __name__ == "__main__":
    main()
