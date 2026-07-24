import streamlit as st
import pandas as pd
from database import add_lead, get_leads, dashboard_stats

# Page Configuration
st.set_page_config(
    page_title="Sales CRM",
    page_icon="📊",
    layout="wide"
)

# Sidebar
st.sidebar.title("📊 Sales CRM")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "➕ Add Lead",
        "📋 View Leads",
        "🔍 Search Leads",
        "📈 Analytics"
    ]
)

# Dashboard
if menu == "🏠 Dashboard":

    st.title("📊 Sales CRM Dashboard")

    col1, col2, col3 = st.columns(3)

    total, won, lost = dashboard_stats()

    with col1:
        st.metric("📋 Total Leads", total)

    with col2:
        st.metric("🏆 Won Deals", won)

    with col3:
        st.metric("❌ Lost Deals", lost)

    st.info("Welcome! Start by adding your first lead.")

# Add Lead
elif menu == "➕ Add Lead":

    st.title("➕ Add New Lead")

    name = st.text_input("Customer Name")

    company = st.text_input("Company")

    email = st.text_input("Email")

    phone = st.text_input("Phone Number")

    status = st.selectbox(
        "Lead Status",
        [
            "New",
            "Contacted",
            "Qualified",
            "Won",
            "Lost"
        ]
    )

    if st.button("Save Lead"):

        add_lead(name, company, email, phone, status)

        st.success("Lead Added Successfully!")

# View Leads
elif menu == "📋 View Leads":

    st.title("📋 All Leads")

    leads = get_leads()

    if len(leads) == 0:
        st.warning("No leads found!")

    else:

        df = pd.DataFrame(
            leads,
            columns=[
                "ID",
                "Customer Name",
                "Company",
                "Email",
                "Phone",
                "Status"
            ]
        )

        st.dataframe(df, use_container_width=True)

# Search
elif menu == "🔍 Search Leads":
    st.title("🔍 Search Leads")

# Analytics
elif menu == "📈 Analytics":
    st.title("📈 Analytics")