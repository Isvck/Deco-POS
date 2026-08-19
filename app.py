import streamlit as st
import pandas as pd
import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Deco-POS System", layout="wide", initial_sidebar_state="expanded")

# --- ADMIN PASSWORD CONFIGURATION ---
ADMIN_PASSWORD = "0504adn"

# --- DARK THEME STYLING (CosyPOS UI) ---
st.markdown("""
<style>
    /* Dark Background Override */
    .stApp {
        background-color: #121824;
        color: #e2e8f0;
    }
    
    /* Category Card Tiles */
    .cat-card {
        background: linear-gradient(135deg, #1e293b, #0f172a);
        border-radius: 12px;
        padding: 18px;
        text-align: center;
        border: 1px solid #334155;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
    }
    .cat-title {
        font-weight: 700;
        font-size: 16px;
        color: #f8fafc;
    }
    
    /* Product Item Tiles */
    .item-card {
        background: #1e293b;
        border-radius: 14px;
        padding: 16px;
        border: 1px solid #334155;
        margin-bottom: 12px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
    }
    .item-title {
        font-weight: 600;
        font-size: 15px;
        color: #ffffff;
    }
    .item-price {
        font-weight: 700;
        font-size: 16px;
        color: #38bdf8;
        margin: 4px 0 10px 0;
    }

    /* Right Side Order Summary Panel */
    .order-panel {
        background: #1e293b;
        border-radius: 16px;
        padding: 20px;
        border: 1px solid #334155;
    }
</style>
""", unsafe_allow_html=True)

# --- INITIALIZE SESSION STATE ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "username" not in st.session_state:
    st.session_state.username = None
if "cart" not in st.session_state:
    st.session_state.cart = {}

# --- INITIALIZE DATA STRUCTURES ---
if "categories" not in st.session_state:
    st.session_state.categories = pd.DataFrame([
        {"ID": 1, "Name": "Wall Putty & Plaster", "Description": "Deco-Mix surface coating products", "Is Active": True}
    ])

if "customers" not in st.session_state:
    st.session_state.customers = pd.DataFrame([
        {"ID": 101, "Name": "Walk-in Customer", "Phone": "-", "Address": "Dar es Salaam", "Total Purchase": 0.0, "Total Paid": 0.0, "Total Due": 0.0}
    ])

if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"ID": 1, "Serial Number": "DM-001", "Product Name": "Deco-Mix Wall Putty Texture", "Category": "Wall Putty & Plaster", "Buy Price": 18000.0, "Sell Price": 25000.0, "Qty": 100, "Icon": "🧱"},
        {"ID": 2, "Serial Number": "DM-002", "Product Name": "Deco-Mix Adhesive Plaster", "Category": "Wall Putty & Plaster", "Buy Price": 15000.0, "Sell Price": 22000.0, "Qty": 100, "Icon": "🏗️"}
    ])

if "sales" not in st.session_state:
    st.session_state.sales = pd.DataFrame([
        {"Invoice No": "INV-1001", "Customer": "Walk-in Customer", "Product": "Deco-Mix Wall Putty Texture x2", "Total Items": 2, "Subtotal": 50000.0, "Discount": 0.0, "Grand Total": 50000.0, "Paid Amount": 50000.0, "Due Amount": 0.0, "Payment Method": "Lipa Kwa Simu (M-Pesa)", "Date": str(datetime.date.today())}
    ])

if "suppliers" not in st.session_state:
    st.session_state.suppliers = pd.DataFrame([
        {"ID": 201, "Name": "Deco-Mix Factory", "Phone": "+255788112233", "Address": "Dar es Salaam", "Is Active": True}
    ])

if "purchases" not in st.session_state:
    st.session_state.purchases = pd.DataFrame([
        {"Purchase No": "PUR-501", "Supplier": "Deco-Mix Factory", "Total Pieces": 200, "Total Amount": 3300000.0, "Paid Amount": 3300000.0, "Due Amount": 0.0, "Date": str(datetime.date.today())}
    ])

if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame([
        {"ID": 1, "Title": "Transport & Logistics", "Category": "Operations", "Amount": 50000.0, "Expense Date": str(datetime.date.today())}
    ])

if "payments" not in st.session_state:
    st.session_state.payments = pd.DataFrame([
        {"ID": 1, "Type": "Customer Payment", "Reference No": "INV-1001", "Amount": 50000.0, "Method": "Lipa Kwa Simu (M-Pesa)", "Date": str(datetime.date.today())}
    ])

if "activity_logs" not in st.session_state:
    st.session_state.activity_logs = pd.DataFrame([
        {"Timestamp": str(datetime.datetime.now())[:19], "User": "System", "Action": "App Started", "Table": "System"}
    ])

# ----------------------------------------------------
# LOGIN PORTAL
# ----------------------------------------------------
if not st.session_state.logged_in:
    st.title("🔑 Deco-POS Portal")
    st.subheader("Sign in to access POS System")

    col1, col2 = st.columns(2)
    with col1:
        role = st.selectbox("Account Role", ["Cashier (Staff)", "Admin / Manager"])
        user_name_input = st.text_input("Staff Name", "Cashier 1" if role == "Cashier (Staff)" else "Admin User")
        
    with col2:
        pin = st.text_input("Passcode / Password", type="password")

    if st.button("Sign In", use_container_width=True, type="primary"):
        if role == "Admin / Manager":
            if pin == ADMIN_PASSWORD:
                st.session_state.logged_in = True
                st.session_state.user_role = "Admin"
                st.session_state.username = user_name_input
                st.rerun()
            else:
                st.error("Incorrect Admin Password! Access Denied.")
        else:
            st.session_state.logged_in = True
            st.session_state.user_role = "Cashier"
            st.session_state.username = user_name_input
            st.rerun()

else:
    # ----------------------------------------------------
    # LOGGED IN INTERFACE
    # ----------------------------------------------------
    st.sidebar.markdown("### 🏢 DECO-POS")
    st.sidebar.caption(f"User: **{st.session_state.username}** ({st.session_state.user_role})")

    if st.sidebar.button("🚪 Switch User"):
        st.session_state.logged_in = False
        st.session_state.user_role = None
        st.session_state.username = None
        st.session_state.cart = {}
        st.rerun()

    if st.session_state.user_role == "Admin":
        nav_options = [
            "🖥️ Dark POS Terminal",
            "📊 Dashboard",
            "📋 Sales List",
            "👥 Customers",
            "📦 Stock Inventory",
            "🛍️ Purchases",
            "🚚 Suppliers",
            "📂 Categories",
            "💳 Payments",
            "💸 Expenses",
            "⚠️ Due Reminders",
            "📈 Reports",
            "👤 Users Management",
            "📜 Activity Logs",
            "⚙️ System Settings"
        ]
    else:
        nav_options = [
            "🖥️ Dark POS Terminal",
            "📋 Sales List",
            "👥 Customers"
        ]

    menu = st.sidebar.radio("NAVIGATION", nav_options)

    # ----------------------------------------------------
    # DARK POS TERMINAL (CosyPOS Style)
    # ----------------------------------------------------
    if menu == "🖥️ Dark POS Terminal":
        col_main, col_order = st.columns([2.3, 1.2])

        # LEFT SIDE: CATEGORIES & PRODUCT TILE CARDS
        with col_main:
            st.text_input("🔍 Search products...", placeholder="Type product name or serial number")
            
            st.markdown("##### Categories")
            cat_c1, cat_c2, cat_c3 = st.columns(3)
            with cat_c1:
                st.markdown("<div class='cat-card'><div class='cat-title'>🧱 Wall Putty</div></div>", unsafe_allow_html=True)
            with cat_c2:
                st.markdown("<div class='cat-card'><div class='cat-title'>🏗️ Plaster</div></div>", unsafe_allow_html=True)
            with cat_c3:
                st.markdown("<div class='cat-card'><div class='cat-title'>🎨 All Coatings</div></div>", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("##### Products")

            items = st.session_state.inventory.to_dict("records")
            grid_cols = st.columns(2)

            for idx, item in enumerate(items):
                col_i = idx % 2
                with grid_cols[col_i]:
                    st.markdown(f"""
                    <div class="item-card">
                        <div class="item-title">{item['Icon']} {item['Product Name']}</div>
                        <div class="item-price">TZS {item['Sell Price']:,.0f}</div>
                    </div>
                    """, unsafe_allow_html=True)

                    btn_c1, btn_c2, btn_c3 = st.columns([1, 1, 1])
                    item_id = item['ID']
                    current_qty = st.session_state.cart.get(item_id, {}).get("qty", 0)

                    with btn_c1:
                        if st.button("➖", key=f"sub_{item_id}"):
                            if item_id in st.session_state.cart:
                                st.session_state.cart[item_id]["qty"] -= 1
                                if st.session_state.cart[item_id]["qty"] <= 0:
                                    del st.session_state.cart[item_id]
                                st.rerun()

                    with btn_c2:
                        st.markdown(f"<div style='text-align: center; font-weight: bold; padding-top: 5px;'>{current_qty}</div>", unsafe_allow_html=True)

                    with btn_c3:
                        if st.button("➕", key=f"add_{item_id}"):
                            if item_id not in st.session_state.cart:
                                st.session_state.cart[item_id] = {"item": item, "qty": 1}
                            else:
                                st.session_state.cart[item_id]["qty"] += 1
                            st.rerun()

        # RIGHT SIDE: ORDER PANEL SUMMARY
        with col_order:
            st.markdown("<div class='order-panel'>", unsafe_allow_html=True)
            st.subheader("Order Summary")
            
            cust_name = st.selectbox("Customer", st.session_state.customers["Name"].tolist())
            st.markdown("---")

            subtotal = 0.0
            total_items = 0

            if not st.session_state.cart:
                st.caption("No items added yet. Click ➕ on any product.")
            else:
                for k, v in list(st.session_state.cart.items()):
                    item_obj = v["item"]
                    qty_val = v["qty"]
                    line_total = qty_val * item_obj["Sell Price"]
                    subtotal += line_total
                    total_items += qty_val
                    
                    st.markdown(f"**{item_obj['Product Name']}** x{qty_val}")
                    st.caption(f"TZS {line_total:,.0f}")
                    st.markdown("---")

            st.write(f"Subtotal: **TZS {subtotal:,.0f}**")
            discount = st.number_input("Discount (TZS)", min_value=0.0, value=0.0)
            grand_total = max(0.0, subtotal - discount)
            st.markdown(f"### Total: TZS {grand_total:,.0f}")

            st.markdown("##### Payment Method")
            pay_method = st.radio(
                "Mode",
                ["Cash", "Bank Transfer", "Lipa Kwa Simu (M-Pesa)"],
                label_visibility="collapsed"
            )

            paid_amt = st.number_input("Paid Amount (TZS)", min_value=0.0, value=grand_total)

            if st.button("Place Order", use_container_width=True, type="primary"):
                if not st.session_state.cart:
                    st.error("Cart is empty!")
                else:
                    due_amt = max(0.0, grand_total - paid_amt)
                    inv_no = f"INV-{len(st.session_state.sales) + 1001}"
                    
                    new_sale = {
                        "Invoice No": inv_no, "Customer": cust_name, "Product": f"{total_items} Items",
                        "Total Items": total_items, "Subtotal": subtotal, "Discount": discount,
                        "Grand Total": grand_total, "Paid Amount": paid_amt, "Due Amount": due_amt,
                        "Payment Method": pay_method, "Date": str(datetime.date.today())
                    }
                    st.session_state.sales = pd.concat([st.session_state.sales, pd.DataFrame([new_sale])], ignore_index=True)
                    st.session_state.cart = {}
                    st.success(f"Order {inv_no} placed successfully!")
                    st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)

    # ----------------------------------------------------
    # OTHER PAGES
    # ----------------------------------------------------
    elif menu == "📊 Dashboard":
        st.title("System Dashboard Overview")
        col1, col2, col3, col4, col5 = st.columns(5)
        total_sales_val = st.session_state.sales["Grand Total"].sum()
        total_stock_qty = st.session_state.inventory["Qty"].sum()
        
        col1.metric("TODAY SALES", f"TZS {total_sales_val:,.0f}")
        col2.metric("CUSTOMER DUE", "TZS 0")
        col3.metric("SUPPLIER DUE", "TZS 0")
        col4.metric("STOCK UNITS", f"{total_stock_qty} Pcs")
        col5.metric("EXPENSES", "TZS 50,000")

    elif menu == "📋 Sales List":
        st.title("📋 All Sales Transactions")
        st.dataframe(st.session_state.sales, use_container_width=True)

    elif menu == "👥 Customers":
        st.title("👥 Customer Ledgers")
        st.dataframe(st.session_state.customers, use_container_width=True)

    elif menu == "📦 Stock Inventory":
        st.title("📦 Stock Inventory Management")
        st.dataframe(st.session_state.inventory, use_container_width=True)

    elif menu == "🛍️ Purchases":
        st.title("🛍️ Factory Purchases")
        st.dataframe(st.session_state.purchases, use_container_width=True)

    elif menu == "🚚 Suppliers":
        st.title("🚚 Supplier Directory")
        st.dataframe(st.session_state.suppliers, use_container_width=True)

    elif menu == "📂 Categories":
        st.title("📂 Product Categories")
        st.dataframe(st.session_state.categories, use_container_width=True)

    elif menu == "💳 Payments":
        st.title("💳 Payment Transactions")
        st.dataframe(st.session_state.payments, use_container_width=True)

    elif menu == "💸 Expenses":
        st.title("💸 Store Expenses Tracker")
        st.dataframe(st.session_state.expenses, use_container_width=True)

    elif menu == "⚠️ Due Reminders":
        st.title("⚠️ Outstanding Dues")
        due_cust = st.session_state.sales[st.session_state.sales["Due Amount"] > 0]
        st.dataframe(due_cust if not due_cust.empty else "No outstanding customer dues.", use_container_width=True)

    elif menu == "📈 Reports":
        st.title("📈 Business Reports & Profitability")
        st.write("Full profit and loss analysis for Deco-Mix sales.")

    elif menu == "👤 Users Management":
        st.title("👤 Staff Accounts & Roles")
        st.dataframe(pd.DataFrame([
            {"Role": "Admin / Manager", "Password": "••••••••", "Permissions": "Full System Access"},
            {"Role": "Cashier (Staff)", "Password": "None required", "Permissions": "POS Register, Sales List, Customers"}
        ]), use_container_width=True)

    elif menu == "📜 Activity Logs":
        st.title("📜 Activity Audit Trail")
        st.dataframe(st.session_state.activity_logs, use_container_width=True)

    elif menu == "⚙️ System Settings":
        st.title("⚙️ Store Configuration")
        st.text_input("Store Name", "Deco POS")
        st.text_input("Currency Symbol", "TZS")
        st.button("Save Settings")
