import pandas as pd
import random
import os
from datetime import datetime, timedelta

# 1. 確保 data folder 存在
if not os.path.exists('data'):
    os.makedirs('data')

# ==========================================
# 2. 極豐富產品目錄 (2021-2022 Era)
# ==========================================
products_catalog = [
    # --- 智能電話 (Smartphones) ---
    {"name": "iPhone 13 Pro Max (256GB)", "category": "Smartphones", "price": 9399},
    {"name": "iPhone 13 Mini (128GB)", "category": "Smartphones", "price": 5999},
    {"name": "iPhone 12 Pro (Refurbished)", "category": "Smartphones", "price": 6500},
    {"name": "Samsung Galaxy S21 Ultra", "category": "Smartphones", "price": 9698},
    {"name": "Samsung Galaxy Z Fold 3", "category": "Smartphones", "price": 14598},
    {"name": "Google Pixel 6 Pro", "category": "Smartphones", "price": 6800},
    {"name": "Sony Xperia 1 III", "category": "Smartphones", "price": 9299},
    {"name": "Xiaomi Mi 11 Ultra", "category": "Smartphones", "price": 8499},

    # --- 手提電腦 (Laptops) ---
    {"name": "MacBook Pro 14 M1 Pro", "category": "Laptops", "price": 15999},
    {"name": "MacBook Pro 16 M1 Max", "category": "Laptops", "price": 26999},
    {"name": "MacBook Air M1 (Entry)", "category": "Laptops", "price": 7799},
    {"name": "Dell XPS 13 OLED (9310)", "category": "Laptops", "price": 11999},
    {"name": "Lenovo ThinkPad X1 Carbon Gen 9", "category": "Laptops", "price": 13500},
    {"name": "ASUS ROG Zephyrus G14", "category": "Laptops", "price": 12998},
    {"name": "Microsoft Surface Laptop 4", "category": "Laptops", "price": 8988},

    # --- 遊戲娛樂 (Gaming) ---
    {"name": "PlayStation 5 Disc Edition", "category": "Gaming", "price": 3980},
    {"name": "PlayStation 5 Digital", "category": "Gaming", "price": 3180},
    {"name": "Nintendo Switch OLED White", "category": "Gaming", "price": 2680},
    {"name": "Xbox Series X", "category": "Gaming", "price": 3880},
    {"name": "Elden Ring (PS5 Game)", "category": "Gaming", "price": 479},
    {"name": "DualSense Controller (White)", "category": "Gaming", "price": 548},
    {"name": "Logitech G Pro X Superlight", "category": "Gaming", "price": 1299},
    {"name": "Razer BlackWidow V3 Pro", "category": "Gaming", "price": 1590},

    # --- 智能家居 / 攝影 (Smart Home & Cam) ---
    {"name": "Sony A7 IV Body", "category": "Camera", "price": 16990},
    {"name": "Fujifilm X100V", "category": "Camera", "price": 10500},
    {"name": "DJI Mini 3 Pro Drone", "category": "Camera", "price": 6099},
    {"name": "GoPro HERO 10 Black", "category": "Camera", "price": 3200},
    {"name": "Dyson V15 Detect Absolute", "category": "Home", "price": 6080},
    {"name": "Roborock S7 Robot Vacuum", "category": "Home", "price": 4599},
    {"name": "Philips Hue Starter Kit", "category": "Home", "price": 1400},
    {"name": "Apple HomePod Mini", "category": "Home", "price": 749},

    # --- 電腦配件 (Accessories) ---
    {"name": "MX Master 3S Mouse", "category": "Accessories", "price": 899},
    {"name": "Keychron K2 v2 Aluminum", "category": "Accessories", "price": 740},
    {"name": "Dell UltraSharp 27 4K (U2723QE)", "category": "Accessories", "price": 4800},
    {"name": "CalDigit TS4 Dock", "category": "Accessories", "price": 2800},
    {"name": "Samsung T7 Shield 1TB SSD", "category": "Accessories", "price": 950},
    {"name": "Sony WH-1000XM4 Headphones", "category": "Accessories", "price": 2200},
    {"name": "AirPods Pro (MagSafe)", "category": "Accessories", "price": 1849},
    {"name": "Apple Polishing Cloth", "category": "Accessories", "price": 149} # 信仰之布
]

# ==========================================
# 3. 生成庫存數據 (Inventory)
# ==========================================
inventory_data = []
sku_counter = 2001 # SKU 從 2001 開始

# 設定 2021-2022 日期範圍
start_date = datetime(2021, 1, 1)
end_date = datetime(2022, 12, 31)
days_between = (end_date - start_date).days

for item in products_catalog:
    sku = f"SKU-{sku_counter}"
    sku_counter += 1
    
    # 隨機生成最後入貨日 (2022 年下半年)
    # 讓庫存看起來是這兩年運作後的結果
    random_days = random.randint(days_between - 180, days_between)
    last_restock = start_date + timedelta(days=random_days)
    
    inventory_data.append({
        'SKU': sku,
        'Product_Name': item['name'],
        'Category': item['category'],
        'Stock': random.randint(0, 80), # 有些可能剛好賣光 (0)
        'Unit_Price': item['price'],
        'Location': f"Row-{random.choice(['A','B','C','D'])}-{random.randint(1, 30)}",
        'Last_Restock': last_restock.strftime("%Y-%m-%d")
    })

df_inventory = pd.DataFrame(inventory_data)

# ==========================================
# 4. 生成大量歷史交易 (Big Data for Charts)
# ==========================================
history_data = []
users = ["Admin", "Alex", "Sarah", "Ken", "Davie", "System_Auto"]

# 生成 800 筆交易！(讓圖表看起來很豐富)
print("正在生成 800 筆模擬交易... 請稍候")

for _ in range(800):
    item = random.choice(inventory_data)
    
    # 隨機日期：平均分佈在 2021-2022
    random_days = random.randint(0, days_between)
    tx_date = start_date + timedelta(days=random_days, hours=random.randint(8, 22))
    
    # 90% 銷售 (Sales), 10% 入貨 (Restock)
    if random.random() > 0.1:
        trans_type = "Sales (Outbound)"
        # 貴價野買 1 件，平野可能買多幾件
        if item['Unit_Price'] > 5000:
            qty = 1
        else:
            qty = random.randint(1, 3)
            
        total_amt = qty * item['Unit_Price']
        note = f"INV-{tx_date.strftime('%y%m')}-{random.randint(1000,9999)}"
    else:
        trans_type = "Restock (Inbound)"
        qty = random.randint(5, 20)
        total_amt = 0
        note = "Supplier Restock Batch"

    history_data.append({
        'Time': tx_date.strftime("%Y-%m-%d %H:%M"),
        'Type': trans_type,
        'SKU': item['SKU'],
        'Product': item['Product_Name'],
        'Quantity': qty,
        'Unit_Price': item['Unit_Price'],
        'Total_Amount': total_amt,
        'User': random.choice(users),
        'Note': note
    })

df_history = pd.DataFrame(history_data)
# 按時間排序
df_history = df_history.sort_values(by='Time', ascending=False)

# ==========================================
# 5. 儲存
# ==========================================
file_path = os.path.join('data', 'erp_system.xlsx')
with pd.ExcelWriter(file_path) as writer:
    df_inventory.to_excel(writer, sheet_name='Inventory', index=False)
    df_history.to_excel(writer, sheet_name='History', index=False)

print(f"✅ 成功！")
print(f"   - 產品總數: {len(df_inventory)} 款")
print(f"   - 交易紀錄: {len(df_history)} 筆 (2021-2022)")
print(f"   - 檔案位置: {file_path}")