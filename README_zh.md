# 💼 Excel 驅動輕量級 ERP 系統 (數碼轉型過渡方案)

> **[Read in English](README.md)**

## 📖 項目背景與設計理念

本項目是一個為傳統中小企 (SME) 設計的**數碼化過渡演示 (Digital Transformation Demo)**，涵蓋倉庫管理、銷售錄入及物流追蹤功能。

### 💡 為什麼不直接使用大型 ERP？

許多企業在數碼轉型時面臨兩難：繼續使用 Excel 效率低且易出錯；但一次性遷移至大型 Database 系統 (如 SQL/Cloud ERP) 又會導致**業務受阻 (Business Disruption)**，且員工培訓成本極高。

### ✅ 本項目的定位：中轉選項 (The Bridge Option)

此 Demo 提供了一個**「非破壞性」**的解決方案。它在不改變現有 Excel 數據結構的前提下，為企業引入現代化的 ERP 網頁介面。

- **降低風險：** 業務人員可繼續存取底層 Excel 檔案，無需擔心數據鎖死。
- **平滑過渡：** 透過此工具先理順庫存邏輯 (SKU, 先入先出)，待流程成熟後，再將後端無縫遷移至正規數據庫。

---

## 📸 系統介面預覽

| **總覽儀表板** | **庫存管理** |
|:---:|:---:|
| <img src="preview/dashboard_overview.png" width="400"/> | <img src="preview/dashboard_inventory.png" width="400"/> |

### 操作演示
![System Demo](preview/demo.gif)

---

- **📊 商業儀表板 (BI Dashboard):** 即時將 Excel 靜態數據轉化為 2021-2022 年度的動態銷售圖表。
- **🏭 智能倉庫 (WMS):** 支援 SKU 搜尋、倉位管理及低庫存預警。
- **🛡️ 邏輯驗證:** 系統會自動檢查庫存量，防止「超賣」或「負庫存」的人為錯誤。
- **📝 審計追蹤 (Audit Trail):** 完整記錄每一筆出入貨的操作人與時間。

---

## ⚠️ 技術聲明 (重要)

**本系統設計目的為「過渡性工具」或「概念驗證 (PoC)」，不建議作為長期高負載的生產系統。**

1.  **並發限制：** 由於 Excel 並非交易型數據庫 (Transactional DB)，本系統不支援多用戶同時寫入。
2.  **數據量限制：** 隨著數據增長 (如超過 10 萬行)，讀寫效能會有所下降。
3.  **升級路徑：** 本項目的代碼採用模組化設計 (`Modular Design`)。當業務規模擴大時，開發人員可以輕易將後端的 Excel 讀寫模組替換為 SQL 數據庫連接，而無需重寫前端介面。

---

## 🛠️ 如何運行

1.  **安裝依賴庫:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **生成測試數據:**
    ```bash
    python generate_data.py
    # 系統會自動生成包含 2021-2022 年度產品及交易紀錄的 Excel 檔案
    ```
3.  **啟動系統:**
    ```bash
    streamlit run main.py
    ```
