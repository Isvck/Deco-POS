import streamlit as st
import pandas as pd
import datetime

# --- PAGE CONFIG ---
st.set_page_config(page_title="Shop POS", layout="wide")

# --- INITIALIZE DATABASE (Session State) ---
if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Item Name": "Beef Cut - Prime", "Category": "Meat", "Opening Stock": 50, "Current Stock": 40, "Cost Price": 5.0, "Selling Price": 8.0},
        {"Item Name": "Goat Meat - Whole", "Category": "Meat", "Opening Stock": 30, "Current Stock": 25, "Cost Price": 20.0, "Selling Price": 30.0},
        {"Item Name": "Chicken Pack", "Category": "Meat", "Opening Stock": 100, "Current Stock": 85, "Cost Price": 4.0, "Selling Price": 6.5}
    ])

if "sales" not in st.session_state:
    st.session_state.sales = pd.DataFrame(columns=[
        "Date", "Transaction Details", "Item Name", "Quantity Sold", "Mode of Payment", "Total Revenue", "Total Cost", "Net Profit"
    ])

# --- NAVIGATION ---
st.sidebar.title("Shop Navigation")
menu = st.sidebar.radio("Select View", ["Cashier Register", "Manager Dashboard"])

# ----------------------------------------------------
# 1. CASHIER REGISTER (Public Staff Screen)
# ----------------------------------------------------
if menu == "Cashier Register":
    st.header("🛒 Cashier Sales Register")
    st.caption("Record new customer transactions below.")

    items_list = st.session_state.inventory["Item Name"].tolist()

    with st.form("sale_form"):
        tx_details = st.text_input("Transaction Details / Note", "Walk-in sale")
        selected_item = st.selectbox("Select Item", items_list)
        qty = st.number_input("Quantity Sold", min_value=1, value=1, step=1)
        payment_mode = st.selectbox("Mode of Payment", ["Cash", "M-Pesa / Mobile Money", "Bank Transfer", "Card"])
        
        submit = st.form_submit_button("Record Sale")

    if submit:
        # Get product pricing
        item_data = st.session_state.inventory[st.session_state.inventory["Item Name"] == selected_item].iloc[0]
        cost_p = item_data["Cost Price"]
        sell_p = item_data["Selling Price"]

        revenue = qty * sell_p
        cost = qty * cost_p
        profit = revenue - cost

        # Deduct stock
        idx = st.session_state.inventory[st.session_state.inventory["Item Name"] == selected_item].index[0]
        st.session_state.inventory.loc[idx, "Current Stock"] -= qty

        # Append to sales log
        new_sale = {
            "Date": datetime.date.today().strftime("%Y-%m-%d"),
            "Transaction Details": tx_details,
            "Item Name": selected_item,
            "Quantity Sold": qty,
            "Mode of Payment": payment_mode,
            "Total Revenue": revenue,
            "Total Cost": cost,
            "Net Profit": profit
        }
        st.session_state.sales = pd.concat([st.session_state.sales, pd.DataFrame([new_sale])], ignore_index=True)
        st.success(f"Sale recorded successfully! Total: ${revenue:.2f}")

# ----------------------------------------------------
# 2. MANAGER DASHBOARD (Private View)
# ----------------------------------------------------
elif menu == "Manager Dashboard":
    st.header("🔒 Private Manager Dashboard")
    password = st.text_input("Enter Admin Password", type="password")

    if password == "1234":  # Change to your preferred password
        st.success("Access Granted")
        
        # Key Metrics
        total_rev = st.session_state.sales["Total Revenue"].sum() if not st.session_state.sales.empty else 0.0
        total_profit = st.session_state.sales["Net Profit"].sum() if not st.session_state.sales.empty else 0.0

        col1, col2 = st.columns(2)
        col1.metric("Total Sales Revenue", f"${total_rev:.2f}")
        col2.metric("Total Net Profit", f"${total_profit:.2f}")

        st.subheader("Current Inventory Stock")
        st.dataframe(st.session_state.inventory)

        st.subheader("Completed Sales History")
        st.dataframe(st.session_state.sales)
    elif password:
        st.error("Incorrect password!")
