import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Inventory Forecasting System",
    layout="wide"
)

st.markdown("""
<style>
    .main {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------
# API FUNCTIONS
# ---------------------------

def get_products():
    return requests.get(f"{API_URL}/products/").json()

def get_forecast(product_id):
    return requests.get(f"{API_URL}/forecast/{product_id}").json()

def get_demand(product_id):
    return requests.get(f"{API_URL}/demand/{product_id}").json()


# ---------------------------
# SIDEBAR NAVIGATION
# ---------------------------

st.sidebar.title("📊 Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Product Comparison"]
)

products = get_products()
product_map = {p["name"]: p["id"] for p in products}
product_names = list(product_map.keys())


if page == "Dashboard":

    st.title("📦 Inventory Forecast Dashboard")

    selected_product = st.selectbox(
        "Select Product",
        product_names
    )

    product_id = product_map[selected_product]

    forecast = get_forecast(product_id)
    demand = get_demand(product_id)

    # ---------------------------
    # KPI SECTION
    # ---------------------------

    st.subheader("Key Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Avg Daily Demand",
        forecast["average_daily_demand"]
    )

    col2.metric(
        "Safety Stock",
        forecast["safety_stock"]
    )

    col3.metric(
        "Reorder Point",
        forecast["reorder_point"]
    )

    # ---------------------------
    # ALERT SECTION
    # ---------------------------

    if forecast["reorder_required"]:
        st.error("🚨 REORDER REQUIRED")
    else:
        st.success("Stock levels are healthy")

    # ---------------------------
    # DEMAND CHART
    # ---------------------------

    st.subheader("Demand Trend")

    df = pd.DataFrame(demand)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    st.line_chart(df.set_index("date")["quantity"])



if page == "Product Comparison":

    st.title("📊 Product Comparison Overview")

    selected_products = st.multiselect(
        "Select Products",
        product_names,
        default=product_names[:2]
    )

    comparison_data = []

    for name in selected_products:
        product_id = product_map[name]
        forecast = get_forecast(product_id)

        comparison_data.append({
            "Product": name,
            "Avg Daily Demand": forecast["average_daily_demand"],
            "Safety Stock": forecast["safety_stock"],
            "Reorder Point": forecast["reorder_point"],
            "Reorder Needed": forecast["reorder_required"]
        })

    df_compare = pd.DataFrame(comparison_data)

    st.subheader("Comparison Table")
    st.dataframe(df_compare, use_container_width=True)

    st.subheader("Reorder Status Overview")

    st.bar_chart(
        df_compare.set_index("Product")["Reorder Point"]
    )