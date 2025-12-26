# 📊 Manufacturing KPIs Dashboard & PDF Report

A professional Python-based project for calculating, visualizing, and reporting Manufacturing Key 
Performance Indicators (KPIs) using Excel dashboards and PDF reports.
This project is designed for manufacturing, industrial engineering, operations management, 
and automation analytics use cases.

---

## 🚀 Features

- ✅ Calculate comprehensive Manufacturing KPIs
- 📈 Automatically generate **Excel Dashboard**
  - KPI Cards
  - Bar Charts
  - Pie Charts
- 📄 Automatically generate **PDF KPI Report**
  - KPI Group-wise analysis
  - Bar & Pie visualizations
- 🧩 Modular and scalable code structure
- 🏭 Industry-ready KPIs (Production, Quality, Cost, Maintenance, Supply Chain, Automation, Sustainability)

---

## 📂 Project Structure
manufacturing-kpis/
│
├── data/
│ └── manufacturing_input.xlsx
│
├── outputs/
│ ├── manufacturing_kpis.xlsx
│ ├── manufacturing_kpis_dashboard.xlsx
│ ├── manufacturing_kpis_output.xlsx
│ ├── manufacturing_kpis_professional.xlsx
│ ├── manufacturing_kpis_report.pdf
│
├── screenshots/
│ ├── excel_dashboard.png
│ └── pdf_report.png
│
├── src/
│ ├── excel_dashboard.py
│ ├── kpi_calculator.py
│ ├── kpi_functions.py
│ ├── kpi_visualization.py
│ └── utils.py
│
├── main.py
├── requirements.txt
└── README.md

---

## 📊 KPI Categories Covered

### 🔧 Productivity
- OEE
- Machine Utilization
- Throughput
- Cycle Time
- Takt Time
- Labor Productivity

### 🛠 Maintenance
- MTBF
- MTTR
- Downtime Percentage
- Planned vs Unplanned Maintenance

### 🧪 Quality
- First Pass Yield
- Defect Rate
- PPM
- Scrap Rate
- Rework Rate
- Cost of Poor Quality

### 💰 Cost
- Manufacturing Cost Per Unit
- Material Yield Variance
- Energy Cost Per Unit
- Inventory Carrying Cost
- Overtime Cost Ratio

### 🚚 Supply Chain
- On-Time Delivery
- Inventory Turnover
- Days of Inventory on Hand
- Stockout Rate
- Supplier Defect Rate

### 🤖 Automation & Sustainability
- Automation Rate
- Data Availability Rate
- Model Accuracy
- Carbon Emission per Unit
- Recycling Rate

---

## ⚙️ Installation

1. Clone the repository:
bash
git clone https://github.com/SaharGharib22/manufacturing-kpis.git
cd manufacturing-kpis

2. Create a virtual environment:
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

3. Install dependencies:
pip install -r requirements.txt

---

## ▶️ Usage

1. Place your raw manufacturing data in:
data/manufacturing_input.xlsx

2. Run the main script:
python main.py

3. Outputs will be generated in:
outputs/
├── manufacturing_kpis_dashboard.xlsx
└── manufacturing_kpis_report.pdf

---

## 🧠 Technologies Used

* Python
* Pandas
* OpenPyXL
* Matplotlib
* FPDF
* Excel Analytics

---

## 🎯 Use Cases

* Manufacturing Performance Analysis
* Industrial Engineering Projects
* Operations Management Dashboards
* Continuous Improvement (Lean / Six Sigma)
* Automation & Smart Factory Analytics

---

## 👩‍💻 Author

Sahar Gharib
Industrial & Manufacturing Analytics | Automation | Data & AI
🔗 LinkedIn: (www.linkedin.com/in/sahargharib)