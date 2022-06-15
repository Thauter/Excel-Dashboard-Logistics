import pandas as pd
from datetime import datetime
import os

# 定義 Excel 路徑
DATA_PATH = os.path.join('data', 'erp_system.xlsx')

def load_data():
    """讀取 Inventory 和 History 數據"""
    if not os.path.exists(DATA_PATH):
        return None, None
    
    try:
        df_inv = pd.read_excel(DATA_PATH, sheet_name='Inventory')
        df_inv['SKU'] = df_inv['SKU'].astype(str) # 確保 SKU 係字串
        df_hist = pd.read_excel(DATA_PATH, sheet_name='History')
        return df_inv, df_hist
    except Exception as e:
        print(f"Error loading data: {e}")
        return None, None

def process_transaction(trans_type, sku, qty, user, note):
    """處理交易：更新庫存 + 記錄歷史"""
    df_inv, df_hist = load_data()
    
    if df_inv is None:
        return False, "System Error: Data file missing."

    # 1. 搵產品
    match = df_inv[df_inv['SKU'] == sku]
    if match.empty: 
        return False, "Error: SKU not found!"
    
    idx = match.index[0]
    product_name = df_inv.at[idx, 'Product_Name']
    current_stock = df_inv.at[idx, 'Stock']
    unit_price = df_inv.at[idx, 'Unit_Price']
    
    # 2. 計算總金額
    # 只有 Sales 會有收入 (Revenue)，Restock 當作 0 (或者你可以改做負數代表成本)
    total_amount = unit_price * qty if trans_type == "Sales (Outbound)" else 0
    
    # 3. 更新庫存邏輯
    if trans_type == "Sales (Outbound)":
        if current_stock < qty:
            return False, f"❌ Stock Insufficient! Current: {current_stock}"
        df_inv.at[idx, 'Stock'] = current_stock - qty
        
    elif trans_type == "Restock (Inbound)":
        df_inv.at[idx, 'Stock'] = current_stock + qty
        df_inv.at[idx, 'Last_Restock'] = datetime.now().strftime("%Y-%m-%d")
        
    # 4. 新增歷史紀錄
    new_record = {
        'Time': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'Type': trans_type,
        'SKU': sku,
        'Product': product_name,
        'Quantity': qty,
        'Unit_Price': unit_price,
        'Total_Amount': total_amount,
        'User': user,
        'Note': note
    }
    
    # 使用 concat 取代 append (新版 Pandas 建議)
    df_hist = pd.concat([df_hist, pd.DataFrame([new_record])], ignore_index=True)
    
    # 5. 寫入 Excel
    try:
        with pd.ExcelWriter(DATA_PATH) as writer:
            df_inv.to_excel(writer, sheet_name='Inventory', index=False)
            df_hist.to_excel(writer, sheet_name='History', index=False)
        return True, f"✅ Transaction Success! {product_name} x {qty}"
    except Exception as e:
        return False, f"Save Error: {str(e)}"