import streamlit as st
import pandas as pd
import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Deco-POS System", layout="wide", initial_sidebar_state="expanded")

# --- ADMIN PASSWORD CONFIGURATION ---
ADMIN_PASSWORD = "0504adn"

# --- CUSTOM CSS FOR 3D THEME & CARDS ---
st.markdown("""
<style>
    /* Card design with 3D shadow and hover effect */
    .product-card {
        background: linear-gradient(145deg, #ffffff, #f0f2f5);
        border-radius: 16px;
        box-shadow: 6px 6px 14px #c5c7ca, -6px -6px 14px #ffffff;
        padding: 20px;
        text-align: center;
        margin-bottom: 15px;
        border: 1px solid #e2e8f0;
    }
    .product-title {
        font-weight: 700;
        font-size: 17px;
        color: #1e293b;
        margin-top: 8px;
    }
    .product-price {
        color: #10b981;
        font-size: 19px;
        font-weight: 800;
        margin: 6px 0;
    }
    .product-stock {
        font-size: 13px;
        color: #64748b;
    }
    .cart-box {
        background: #ffffff;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 4px 4px 12px rgba(0,0,0,0.08);
        border: 1px solid #e2e8f0;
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
    st.session_state.cart = []

# --- INITIALIZE DATA STRUCTURES ---
if "categories" not in st.session_state:
    st.session_state.categories = pd.DataFrame([
        {"ID": 1, "Name": "Wall Putty & Plaster", "Description": "Deco-Mix surface coating products", "Is Active": True}
    ])

if "customers" not in st.session_state:
    st.session_state.customers = pd.DataFrame([
        {"ID": 101, "Name": "Walk-in Customer", "Phone": "-", "Address": "Dar es Salaam", "Total Purchase": 0.0, "Total Paid": 0.0, "Total Due": 0.0}
    ])

if "suppliers" not in st.session_state:
    st.session_state.suppliers = pd.DataFrame([
        {"ID": 201, "Name": "Deco-Mix Factory", "Phone": "+255788112233", "Address": "Dar es Salaam", "Is Active": True}
    ])

if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"ID": 1, "Serial Number": "DM-001", "Product Name": "Deco-Mix Wall Putty Texture", "Category": "Wall Putty & Plaster", "Buy Price": 18000.0, "Sell Price": 25000.0, "Qty": 100, "Icon": "🧱"},
        {"ID": 2, "Serial Number": "DM-002", "Product Name": "Deco-Mix Adhesive Plaster", "Category": "Wall Putty & Plaster", "Buy Price": 15000.0, "Sell Price": 22000.0, "Qty": 100, "Icon": "🏗️"}
    ])

if "sales" not in st.session_state:
    st.session_state.sales = pd.DataFrame([
        {"Invoice No": "INV-1001", "Customer": "Walk-in Customer", "Product": "Deco-Mix Wall Putty Texture", "Total Items": 2, "Subtotal": 50000.0, "Discount": 0.0, "Grand Total": 50000.0, "Paid Amount": 50000.0, "Due Amount": 0.0, "Payment Method": "Lipa Kwa Simu (M-Pesa)", "Date": str(datetime.date.today())}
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
# LOGIN SCREEN
# ----------------------------------------------------
if not st.session_state.logged_in:
    st.title("🔑 Deco-POS Login Portal")
    st.subheader("Select your user account to sign in")

    col1, col2 = st.columns(2)
    with col1:
        role = st.selectbox("Select Account Role", ["Cashier (Staff)", "Admin / Manager"])
        user_name_input = st.text_input("Staff Name", "Cashier 1" if role == "Cashier (Staff)" else "Admin User")
        
    with col2:
        pin = st.text_input("Enter Passcode / Password", type="password")

    if st.button("Sign In to Deco-POS", use_container_width=True):
        if role == "Admin / Manager":
            if pin == ADMIN_PASSWORD:
                st.session_state.logged_in = True
                st.session_state.user_role = "Admin"
                st.session_state.username = user_name_input
                st.success("Admin login successful!")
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
    st.sidebar.markdown("### 🏢 DECO-POS SYSTEM")
    st.sidebar.caption(f"Logged in as: **{st.session_state.username}** ({st.session_state.user_role})")

    if st.sidebar.button("🚪 Logout / Switch User"):
        st.session_state.logged_in = False
        st.session_state.user_role = None
        st.session_state.username = None
        st.session_state.cart = []
        st.rerun()

    if st.session_state.user_role == "Admin":
        nav_options = [
            "📊 Dashboard",
            "🧱 3D POS Register",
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
            "🧱 3D POS Register",
            "📋 Sales List",
            "👥 Customers"
        ]

    menu = st.sidebar.radio("MAIN NAVIGATION", nav_options)

    # ----------------------------------------------------
    # 1. DASHBOARD OVERVIEW
    # ----------------------------------------------------
    if menu == "📊 Dashboard":
        st.title("System Dashboard Overview")
        st.markdown("---")

        col1, col2, col3, col4, col5 = st.columns(5)
        total_sales_val = st.session_state.sales["Grand Total"].sum()
        total_stock_qty = st.session_state.inventory["Qty"].sum()
        
        col1.metric("TODAY SALES", f"TZS {total_sales_val:,.0f}")
        col2.metric("CUSTOMER DUE", "TZS 0")
        col3.metric("SUPPLIER DUE", "TZS 0")
        col4.metric("STOCK UNITS", f"{total_stock_qty} Bags/Pcs")
        col5.metric("TOTAL EXPENSES", "TZS 50,000")

        st.markdown("---")

        c1, c2 = st.columns([2, 1])
        with c1:
            st.subheader("📈 Sales Analytics")
            st.line_chart(st.session_state.sales.set_index("Date")["Grand Total"])

        with c2:
            st.subheader("📊 Stock Status")
            st.bar_chart(st.session_state.inventory.set_index("Product Name")["Qty"])

    # ----------------------------------------------------
    # 2. 3D POS REGISTER (GRID CARD THEME)
    # ----------------------------------------------------
    elif menu == "🧱 3D POS Register":
        st.title("🧱 Point of Sale — Product Catalog")

        col_catalog, col_cart = st.columns([2.2, 1.2])

        # LEFT COLUMN: 3D PRODUCT TILES
        with col_catalog:
            st.subheader("Product Inventory")
            
            # Grid of 2 items per row
            items = st.session_state.inventory.to_dict("records")
            cols = st.columns(2)
            
            for idx, item in enumerate(items):
                col_idx = idx % 2
                with cols[col_idx]:
                    st.markdown(f"""
                    <div class="product-card">
                        <div style="font-size: 40px;">{item.get('Icon', '🧱')}</div>
                        <div class="product-title">{item['Product Name']}</div>
                        <div class="product-price">TZS {item['Sell Price']:,.0f}</div>
                        <div class="product-stock">Stock Available: <b>{item['Qty']} Pcs</b></div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button(f"➕ Add to Invoice", key=f"add_{item['ID']}", use_container_width=True):
                        st.session_state.cart.append(item)
                        st.toast(f"Added {item['Product Name']} to Cart!")

        # RIGHT COLUMN: CHECKOUT CART
        with col_cart:
            st.markdown("<div class='cart-box'>", unsafe_allow_html=True)
            st.subheader("🛒 Current Invoice")
            
            cust_name = st.selectbox("Select Customer", st.session_state.customers["Name"].tolist())
            
            if len(st.session_state.cart) == 0:
                st.info("No products selected yet. Click 'Add to Invoice' on a product.")
                subtotal = 0.0
            else:
                cart_df = pd.DataFrame(st.session_state.cart)
                st.dataframe(cart_df[["Product Name", "Sell Price"]], use_container_width=True)
                subtotal = cart_df["Sell Price"].sum()
                
                if st.button("🗑️ Clear Cart"):
                    st.session_state.cart = []
                    st.rerun()

            st.markdown("---")
            st.write(f"**Subtotal:** TZS {subtotal:,.0f}")
            discount = st.number_input("Discount (TZS)", min_value=0.0, value=0.0)
            grand_total = max(0.0, subtotal - discount)
            st.markdown(f"### **Total:** TZS {grand_total:,.0f}")

            pay_method = st.selectbox(
                "Payment Method",
                ["Bank Transfer", "Cash", "Lipa Kwa Simu (M-Pesa)"]
            )
            paid_amt = st.number_input("Paid Amount (TZS)", min_value=0.0, value=grand_total)

            if st.button("✅ Complete Sale", use_container_width=True, type="primary"):
                if len(st.session_state.cart) == 0:
                    st.error("Cannot process an empty sale!")
                else:
                    due_amt = max(0.0, grand_total - paid_amt)
                    inv_no = f"INV-{len(st.session_state.sales) + 1001}"
                    
                    # Record Sale
                    new_sale = {
                        "Invoice No": inv_no, "Customer": cust_name, "Product": f"{len(st.session_state.cart)} Items",
                        "Total Items": len(st.session_state.cart), "Subtotal": subtotal, "Discount": discount,
                        "Grand Total": grand_total, "Paid Amount": paid_amt, "Due Amount": due_amt,
                        "Payment Method": pay_method, "Date": str(datetime.date.today())
                    }
                    st.session_state.sales = pd.concat([st.session_state.sales, pd.DataFrame([new_sale])], ignore_index=True)
                    st.session_state.cart = []
                    st.success(f"Invoice {inv_no} created successfully!")
                    st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

    # ----------------------------------------------------
    # OTHER PAGES
    # ----------------------------------------------------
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
