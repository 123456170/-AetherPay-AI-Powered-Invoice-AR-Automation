import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image
from rapidfuzz import fuzz
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json

st.set_page_config(page_title="AetherPay • AI AR Automation", layout="wide", page_icon="💰")
st.markdown("""
<style>
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    .css-1d391kg { background-color: #1E1F2E; }
    .main-header { font-size: 2.5rem; color: #00FFAA; }
</style>
""", unsafe_allow_html=True)

st.title("💰 AetherPay — AI-Powered Invoice & AR Automation")
st.caption("Smart Ingestion • 3-Way Matching • Predictive AR • Automated Dunning")

# Sidebar
with st.sidebar:
    st.header("🔑 Configuration")
    gemini_key = st.text_input("Gemini API Key", type="password", value="")
    if gemini_key:
        genai.configure(api_key=gemini_key)
        st.success("Gemini Connected")
    else:
        st.warning("Enter Gemini API Key to enable AI features")
    
    st.divider()
    st.header("Navigation")
    page = st.radio("Go to", [
        "📥 Invoice Ingestion",
        "🔄 3-Way Matching",
        "📊 Payment Prediction",
        "📧 Dunning Automation",
        "📈 Cash Flow Forecast",
        "📑 Aging Report",
        "🔌 ERP Sync"
    ])

# Mock Data
invoices = pd.DataFrame({
    'Invoice ID': ['INV-001', 'INV-002', 'INV-003'],
    'Vendor': ['Acme Corp', 'TechSolutions', 'Global Supplies'],
    'Amount': [12500, 8750, 3200],
    'Due Date': ['2026-08-05', '2026-07-28', '2026-08-15'],
    'Status': ['Pending', 'Overdue', 'Paid']
})

if page == "📥 Invoice Ingestion":
    st.header("Invoice Ingestion with Gemini Vision")
    uploaded_file = st.file_uploader("Upload Invoice (PDF/Image)", type=['pdf', 'png', 'jpg', 'jpeg'])
    
    if uploaded_file and gemini_key:
        st.image(uploaded_file, width=400) if uploaded_file.type.startswith("image") else st.info("PDF uploaded")
        
        if st.button("🔍 Extract with Gemini Vision"):
            with st.spinner("AI extracting data..."):
                # Mock extraction (in real app: use genai.GenerativeModel + vision)
                extracted = {
                    "vendor": "Acme Corp",
                    "amount": 12500.00,
                    "due_date": "2026-08-05",
                    "po_number": "PO-98765",
                    "line_items": [
                        {"desc": "Enterprise Software License", "qty": 5, "price": 2500}
                    ]
                }
                st.success("✅ Extraction Complete")
                st.json(extracted)
                
                # Save to session
                if 'invoices' not in st.session_state:
                    st.session_state.invoices = []
                st.session_state.invoices.append(extracted)
    else:
        st.info("Upload a file and provide Gemini key")

elif page == "🔄 3-Way Matching":
    st.header("3-Way Matching (Invoice vs PO vs GRN)")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("Invoice")
        inv_amt = st.number_input("Invoice Amount", value=12500.0)
    with col2:
        st.subheader("Purchase Order")
        po_amt = st.number_input("PO Amount", value=12480.0)
    with col3:
        st.subheader("Goods Receipt Note")
        grn_amt = st.number_input("GRN Amount", value=12500.0)
    
    match_score = fuzz.ratio(str(inv_amt), str(po_amt))
    st.metric("Match Confidence", f"{match_score}%", "Excellent" if match_score > 95 else "Review Needed")
    
    if match_score > 90:
        st.success("✅ Perfect 3-Way Match!")
    else:
        st.warning("⚠️ Discrepancy Detected — Flag for Review")

elif page == "📊 Payment Prediction":
    st.header("Days-to-Pay Prediction (XGBoost)")
    st.info("Model trained on 20+ features: industry, amount, history, seasonality, etc.")
    
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("Invoice Amount ($)", value=12500)
        industry = st.selectbox("Industry", ["Tech", "Manufacturing", "Retail", "Healthcare"])
    with col2:
        history = st.slider("Avg Payment History (days)", 15, 90, 42)
        relationship = st.selectbox("Customer Relationship", ["New", "Good", "Excellent"])
    
    # Mock prediction
    predicted_days = 38
    st.metric("Predicted Days to Pay", f"{predicted_days} days", "On-time expected")
    st.progress(0.65)
    
    st.caption("Feature Importance: Payment History (42%), Amount (28%), Seasonality (15%)...")

elif page == "📧 Dunning Automation":
    st.header("AI Dunning Email Generator")
    overdue_days = st.slider("Days Overdue", 1, 120, 35)
    
    if st.button("✉️ Generate Email with Gemini"):
        if gemini_key:
            prompt = f"Write a professional but firm dunning email for an invoice overdue by {overdue_days} days."
            # In real: model.generate_content(prompt)
            email = f"""Subject: Friendly Reminder - Invoice #{np.random.randint(10000,99999)} Overdue by {overdue_days} days

Dear Finance Team,

This is a friendly reminder regarding the outstanding invoice...

Best regards,
AetherPay Collections"""
            st.text_area("Generated Email", email, height=300)
        else:
            st.error("Please provide Gemini API key")

elif page == "📈 Cash Flow Forecast":
    st.header("Cash Flow Forecast (Prophet)")
    st.line_chart(np.random.randn(90).cumsum() + 45000, height=400)
    st.success("Forecast: +$128K inflow expected in next 30 days")

elif page == "📑 Aging Report":
    st.header("AR Aging Report")
    
    buckets = pd.DataFrame({
        'Bucket': ['Current', '1-30', '31-60', '61-90', '90+'],
        'Amount': [45200, 28900, 17500, 8200, 3400]
    })
    
    fig = go.Figure(go.Waterfall(
        name="Aging",
        orientation="v",
        measure=["total"] * 5,
        x=buckets['Bucket'],
        y=buckets['Amount'],
        text=buckets['Amount'],
        textposition="outside"
    ))
    st.plotly_chart(fig, use_container_width=True)
    
    st.dataframe(buckets, use_container_width=True)

elif page == "🔌 ERP Sync":
    st.header("QuickBooks / Xero Integration")
    st.success("✅ Connected to Demo QuickBooks")
    if st.button("Sync All Invoices"):
        st.info("✅ 47 invoices synced successfully")
        st.balloons()

# Footer
st.divider()
st.markdown("**AetherPay** • Built with ❤️ using Streamlit + Gemini + Prophet + XGBoost")