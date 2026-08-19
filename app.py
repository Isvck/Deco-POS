import streamlit as st
import pandas as pd
import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Deco-POS System", layout="wide", initial_sidebar_state="expanded")

# --- INITIALIZE SESSION DATA STRUCTURES (Based on POS System Blueprint) ---
if "users" not in st.session_state:
    st.session_state.users = pd.DataFrame([
        {"ID": 1, "Full Name": "Admin User", "Email": "admin@decopos.com", "Phone": "+255700000000", "Role": "Admin", "Is Active": True}
    ])

if "categories" not in st.session_state:
    st.session_state.categories = pd.DataFrame([
        {"ID": 1, "Name": "Hardwood", "Description": "High density wood", "Is Active": True},
        {"ID": 2, "Name": "Softwood", "Description": "Light density wood", "Is Active": True}
    ])

if "customers" not in st.session_state:
    st.session_state.customers = pd.DataFrame([
        {"ID": 101, "Name": "John Doe", "Phone": "+255712345678", "Address": "Dar es Salaam", "Total Purchase": 150000.0, "Total Paid": 100000.0, "Total Due": 50000.0}
    ])

if "suppliers" not in st.session_state:
    st.session_state.suppliers = pd.DataFrame([
        {"ID": 201, "Name": "Global Timber Ltd", "Phone": "+255788112233", "Address": "Morogoro", "Is Active": True}
    ])

if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"ID": 1, "Serial Number": "WD-001", "Sub Category": "Teak 2x4", "Width Inch": 2.0, "Length Ft": 12.0, "Cubic Ft": 0.8, "Buy Price": 15000.0, "Sell Price": 22000.0, "Qty": 50, "Status": "Available"}
    ])

if "sales" not in st.session_state:
    st.session_state.sales = pd.DataFrame([
        {"Invoice No": "INV-1001", "Customer": "John Doe", "Total Items": 2, "Subtotal": 44000.0, "Discount": 0.0, "Grand Total": 44000.0, "Paid Amount": 44000.0, "Due Amount": 0.0, "Payment Method": "M-Pesa", "Date": str(datetime.date.today())}
    ])

if "purchases" not in st.session_state:
    st.session_state.purchases = pd.DataFrame([
        {"Purchase No": "PUR-501", "Supplier": "Global Timber Ltd", "Total Pieces": 100, "Total Amount": 1500000.0, "Paid Amount": 1000000.0, "Due Amount": 500000.0, "Date": str(datetime.date.today())}
    ])

if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame([
        {"ID": 1, "Title": "Shop Rent", "Category": "Utilities", "Amount": 250000.0, "Expense Date": str(datetime.date.today())}
    ])

if "payments" not in st.session_state:
    st.session_state.payments = pd.DataFrame([
        {"ID": 1, "Type": "Customer Payment", "Reference No": "INV-1001", "Amount": 44000.0, "Method": "M-Pesa", "Date": str(datetime.date.today())}
    ])

if "activity_logs" not in st.session_state:
    st.session_state.activity_logs = pd.DataFrame([
        {"Timestamp": str(datetime.datetime.now())[:19], "User": "Admin User", "Action": "System Initialized", "Table": "System"}
    ])

# --- SIDEBAR BRANDING & NAVIGATION ---
st.sidebar.markdown("### 🪵 DECO-POS SYSTEM")
st.sidebar.caption("Logged in as: **Admin User**")

menu = st.sidebar.radio(
    "MAIN NAVIGATION",
    [
        "📊 Dashboard",
        "🛒 POS / New Sale",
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
)

# ----------------------------------------------------
# 1. SYSTEM DASHBOARD
# ----------------------------------------------------
if menu == "📊 Dashboard":
    st.title("System Dashboard Overview")

    # Alert Banners
    st.warning("⚠️ **Customer Overdue Alert:** Total Customer Dues pending: TZS 50,000")
    st.info("ℹ️ **Supplier Credit Alert:** Total Supplier Dues pending: TZS 500,000")

    st.markdown("---")

    # Key Statistics Metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("TODAY SALES", "TZS 44,000", "+10%")
    col2.metric("CUSTOMER DUE", "TZS 50,000", delta_color="inverse")
    col3.metric("SUPPLIER DUE", "TZS 500,000", delta_color="inverse")
    col4.metric("STOCK UNITS", f"{st.session_state.inventory['Qty'].sum()} Pcs")
    col5.metric("TOTAL EXPENSES", "TZS 250,000")

    st.markdown("---")

    # Charts Dashboard
    c1, c2 = st.columns([2, 1])

    with c1:
        st.subheader("📈 Sales Analytics")
        sales_data = pd.DataFrame({
            "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            "Revenue (TZS)": [120000, 150000, 200000, 180000, 250000, 310000, 280000]
        })
        st.line_chart(sales_data.set_index("Day"))

    with c2:
        st.subheader("📊 Stock Distribution")
        st.bar_chart(st.session_state.inventory[["Sub Category", "Qty"]].set_index("Sub Category"))

# ----------------------------------------------------
# 2. POS / NEW SALE
# ----------------------------------------------------
elif menu == "🛒 POS / New Sale":
    st.title("🛒 Point of Sale Register")

    with st.form("pos_form"):
        col_a, col_b = st.columns(2)
        with col_a:
            cust_name = st.selectbox("Select Customer", st.session_state.customers["Name"].tolist())
            item_selected = st.selectbox("Select Product", st.session_state.inventory["Sub Category"].tolist())
            qty_sold = st.number_input("Quantity", min_value=1, value=1)

        with col_b:
            discount = st.number_input("Discount (TZS)", min_value=0.0, value=0.0)
            pay_method = st.selectbox("Payment Method", ["Cash", "M-Pesa", "Bank Transfer", "Credit/Due"])
            paid_amt = st.number_input("Paid Amount (TZS)", min_value=0.0, value=0.0)

        submit_sale = st.form_submit_button("Complete Checkout")

    if submit_sale:
        item_row = st.session_state.inventory[st.session_state.inventory["Sub Category"] == item_selected].iloc[0]
        total_price = (qty_sold * item_row["Sell Price"]) - discount
        due_amt = max(0.0, total_price - paid_amt)
        inv_no = f"INV-{len(st.session_state.sales) + 1001}"

        new_sale = {
            "Invoice No": inv_no, "Customer": cust_name, "Total Items": qty_sold,
            "Subtotal": qty_sold * item_row["Sell Price"], "Discount": discount,
            "Grand Total": total_price, "Paid Amount": paid_amt, "Due Amount": due_amt,
            "Payment Method": pay_method, "Date": str(datetime.date.today())
        }
        st.session_state.sales = pd.concat([st.session_state.sales, pd.DataFrame([new_sale])], ignore_index=True)
        st.success(f"Sale recorded successfully! Invoice Number: {inv_no}")

# ----------------------------------------------------
# 3. SALES LIST
# ----------------------------------------------------
elif menu == "📋 Sales List":
    st.title("📋 Completed Sales Records")
    st.dataframe(st.session_state.sales, use_container_width=True)

# ----------------------------------------------------
# 4. CUSTOMERS MANAGEMENT
# ----------------------------------------------------
elif menu == "👥 Customers":
    st.title("👥 Customer Accounts & Ledgers")
    st.dataframe(st.session_state.customers, use_container_width=True)

# ----------------------------------------------------
# 5. STOCK INVENTORY
# ----------------------------------------------------
elif menu == "📦 Stock Inventory":
    st.title("📦 Stock Inventory Management")
    st.dataframe(st.session_state.inventory, use_container_width=True)

# ----------------------------------------------------
# 6. PURCHASES
# ----------------------------------------------------
elif menu == "🛍️ Purchases":
    st.title("🛍️ Supplier Stock Purchases")
    st.dataframe(st.session_state.purchases, use_container_width=True)

# ----------------------------------------------------
# 7. SUPPLIERS
# ----------------------------------------------------
elif menu == "🚚 Suppliers":
    st.title("🚚 Supplier Profiles")
    st.dataframe(st.session_state.suppliers, use_container_width=True)

# ----------------------------------------------------
# 8. CATEGORIES
# ----------------------------------------------------
elif menu == "📂 Categories":
    st.title("📂 Product Categories")
    st.dataframe(st.session_state.categories, use_container_width=True)

# ----------------------------------------------------
# 9. PAYMENTS
# ----------------------------------------------------
elif menu == "💳 Payments":
    st.title("💳 Payment Transactions Ledger")
    st.dataframe(st.session_state.payments, use_container_width=True)

# ----------------------------------------------------
# 10. EXPENSES
# ----------------------------------------------------
elif menu == "💸 Expenses":
    st.title("💸 Business Expenses Tracker")
    st.dataframe(st.session_state.expenses, use_container_width=True)

# ----------------------------------------------------
# 11. DUE REMINDERS
# ----------------------------------------------------
elif menu == "⚠️ Due Reminders":
    st.title("⚠️ Outstanding Dues & Overdue Reminders")
    st.subheader("Customer Overdue Dues")
    due_cust = st.session_state.sales[st.session_state.sales["Due Amount"] > 0]
    st.dataframe(due_cust if not due_cust.empty else "No customer dues pending.", use_container_width=True)

    st.subheader("Supplier Overdue Dues")
    due_supp = st.session_state.purchases[st.session_state.purchases["Due Amount"] > 0]
    st.dataframe(due_supp if not due_supp.empty else "No supplier dues pending.", use_container_width=True)

# ----------------------------------------------------
# 12. REPORTS
# ----------------------------------------------------
elif menu == "📈 Reports":
    st.title("📈 Business Reports & Profitability")
    st.write("Generate full financial summaries, inventory valuations, and profit/loss statements.")

# ----------------------------------------------------
# 13. USERS MANAGEMENT
# ----------------------------------------------------
elif menu == "👤 Users Management":
    st.title("👤 System Staff & Access Roles")
    st.dataframe(st.session_state.users, use_container_width=True)

# ----------------------------------------------------
# 14. ACTIVITY LOGS
# ----------------------------------------------------
elif menu == "📜 Activity Logs":
    st.title("📜 System Audit Trail & Logs")
    st.dataframe(st.session_state.activity_logs, use_container_width=True)

# ----------------------------------------------------
# 15. SYSTEM SETTINGS
# ----------------------------------------------------
elif menu == "⚙️ System Settings":
    st.title("⚙️ System Configuration")
    st.text_input("Store Name", "Deco POS")
    st.text_input("Currency Symbol", "TZS")
    st.button("Save Settings")
