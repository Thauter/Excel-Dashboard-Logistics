# 💼 Excel-Driven Mini ERP System (Digital Transformation Demo)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red) ![Pandas](https://img.shields.io/badge/Data-Pandas-green) ![Status](https://img.shields.io/badge/Status-Proof%20of%20Concept-orange)

> **[按此閱讀繁體中文版 ](README_zh.md)**

## 📖 Project Overview

This project is a **transitional digital solution** designed for SMEs (Small and Medium Enterprises) that currently rely on manual Excel workflows for warehouse, sales, and logistics management.

### 💡 The Problem

Many traditional businesses hesitate to adopt modern ERP systems because "Big Bang" migrations often lead to **operational disruptions**, high learning costs, and data migration risks.

### ✅ The Solution (Bridge Option)

This tool serves as a **low-risk "middleware" option**. It provides a modern Web UI (Dashboard, Validation, WMS) while keeping the underlying data in **Excel format**. This allows businesses to:

1.  **Digitize operations** immediately (Real-time charts, Inventory tracking).
2.  **Avoid business disruption** by maintaining compatibility with existing Excel files.
3.  **Validate the digital workflow** before committing to a full SQL database migration.

---

## 📸 Interface Preview

| **Dashboard Overview** | **Inventory Management** |
|:---:|:---:|
| <img src="preview/dashboard_overview.png" width="400"/> | <img src="preview/dashboard_inventory.png" width="400"/> |

### Live Demo
![System Demo](preview/demo.gif)

---

- **📊 Business Intelligence Dashboard:**
  - Visualizes revenue trends, product performance, and inventory value from 2021-2022 data.
- **🏭 WMS (Warehouse Management System):**
  - SKU-based logic, bin location tracking, and real-time stock monitoring.
- **🛒 Integrated Sales Logic:**
  - Prevents "Negative Stock" with automated validation logic during sales transactions.
- **🔍 Global Search:**
  - Instant search across inventory and historical transaction logs.

---

## ⚠️ Technical Disclaimer & Architecture

**This application is a PROOF OF CONCEPT (PoC) intended for transitional use.**

- **Data Source:** Uses `pandas` and `openpyxl` to interact directly with local `.xlsx` files.
- **Concurrency:** As Excel is not a transactional database, this system is designed for **single-user** or **low-concurrency** environments.
- **Future Scalability:** The code is structured modularly (`src/data_handler.py`). For long-term production use, the backend logic is designed to be easily swapped from Excel to a relational database (e.g., PostgreSQL).

---

## 🛠️ Tech Stack

- **Core:** Python 3.9+
- **Frontend:** Streamlit (for rapid internal tool development)
- **Data Manipulation:** Pandas
- **Visualization:** Plotly Express

## ⚙️ Installation & Run

1.  **Clone the repo:**
    ```bash
    git clone [https://github.com/your-username/mini-erp-demo.git](https://github.com/your-username/mini-erp-demo.git)
    ```
2.  **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Generate Mock Data (2021-2022):**
    ```bash
    python generate_data.py
    ```
4.  **Run the App:**
    ```bash
    streamlit run main.py
    ```

---

## 📬 Contact

Created by **[Thauter]**
