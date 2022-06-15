import streamlit as st
import time
import pandas as pd
# 導入我們自己寫的模組
from src.data_handler import load_data, process_transaction

# --- Page Config ---
st.set_page_config(page_title="Mini-ERP System", layout="wide", page_icon="💼")
st.title("💼 Excel-Driven Mini-ERP (Modular Version)")

# --- Load Data ---
df_inventory, df_history = load_data()

if df_inventory is None:
    st.warning("⚠️ Data file not found. Please run 'generate_data.py' first.")
    st.stop() # 停止執行下面的代碼

# ==========================================
# Sidebar: Search
# ==========================================
st.sidebar.header("🔍 Search System")
search_term = st.sidebar.text_input("Search SKU / Product", "")

# 篩選邏輯 (UI 層面的簡單篩選)
if search_term:
    filtered_inv = df_inventory[df_inventory.apply(lambda x: x.astype(str).str.contains(search_term, case=False).any(), axis=1)]
    filtered_hist = df_history[df_history.apply(lambda x: x.astype(str).str.contains(search_term, case=False).any(), axis=1)]
else:
    filtered_inv = df_inventory
    filtered_hist = df_history

# ==========================================
# Tabs Layout
# ==========================================
tab1, tab2, tab3 = st.tabs(["📊 Business Dashboard", "🛒 Operations", "📜 Audit Logs"])

# --- Tab 1: Dashboard ---
with tab1:
    st.subheader("Business Overview")
    
    # KPI Calculations
    sales_data = df_history[df_history['Type'] == "Sales (Outbound)"]
    total_revenue = sales_data['Total_Amount'].sum()
    inventory_value = (df_inventory['Stock'] * df_inventory['Unit_Price']).sum()
    
    # KPI Cards
    c1, c2, c3 = st.columns(3)
    c1.metric("💰 Total Revenue", f"${total_revenue:,.0f}")
    c2.metric("📦 Inventory Value", f"${inventory_value:,.0f}")
    c3.metric("📝 Total Orders", len(sales_data))
    
    st.markdown("---")
    
    # Charts & Tables
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("#### Top Products by Revenue")
        if not sales_data.empty:
            rev_by_prod = sales_data.groupby('Product')['Total_Amount'].sum().reset_index()
            st.bar_chart(rev_by_prod, x='Product', y='Total_Amount')
        else:
            st.info("No sales yet.")
            
    with col2:
        st.markdown("#### Current Stock")
        st.dataframe(filtered_inv[['Product_Name', 'Stock']], use_container_width=True, hide_index=True)

# --- Tab 2: Operations ---
with tab2:
    st.subheader("Process Transaction")
    
    with st.form("erp_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            trans_type = st.radio("Action", ["Sales (Outbound)", "Restock (Inbound)"], horizontal=True)
            # Create a display list for the dropdown
            sku_display = [f"{row['SKU']} | {row['Product_Name']} (${row['Unit_Price']})" for _, row in df_inventory.iterrows()]
            selected_item = st.selectbox("Select Product", sku_display)
            # Extract SKU (The ID)
            selected_sku = selected_item.split(" | ")[0]
            
        with c2:
            qty = st.number_input("Quantity", min_value=1, value=1)
            user = st.text_input("Operator", "Admin")
        
        note = st.text_input("Note")
        
        submitted = st.form_submit_button("🚀 Submit Transaction")
        
        if submitted:
            # Call the Logic function from src/data_handler.py
            success, msg = process_transaction(trans_type, selected_sku, qty, user, note)
            
            if success:
                st.success(msg)
                time.sleep(1)
                st.rerun() # Refresh app
            else:
                st.error(msg)

# --- Tab 3: Logs ---
with tab3:
    st.subheader("Transaction History")
    if not filtered_hist.empty:
        st.dataframe(filtered_hist.sort_index(ascending=False), use_container_width=True, hide_index=True)
    else:
        st.info("No history found.")