# 🧩 Sales Insights Pipeline (ETL + Dashboard)

Tech Stack: Python, Pandas, PostgreSQL, Metabase
Focus Areas: ETL, Data Transformation, Business Reporting

## 🎯 Project Overview

This project simulates a real-world Sales Analytics Pipeline that extracts, transforms, and loads sales data, and visualizes key KPIs using an interactive Metabase dashboard.

## ⚙️ Workflow

Extract: Sales and customer data from CSVs (data/ folder)

Transform: Cleaned, merged, and enriched using Python (Pandas)

Load: Stored into PostgreSQL database (sales_insights)

Visualize: Built a dashboard in Metabase to display:

Total Revenue & Profit Trends

Top Products & Regions

Channel-wise Sales (Online vs Offline)

Monthly Growth & Customer Metrics

## Dashboard Preview

Here’s a snapshot of the Metabase dashboard:
<img width="1480" height="711" alt="sales_dashboard_overview" src="https://github.com/user-attachments/assets/24043242-0e8a-4ed8-ab28-7fc24d0cc649" />

(Dashboard visualizing KPIs built on PostgreSQL data using Metabase)

## 🧰 Tools Used
Category	Tools
Programming	Python (Pandas, SQLAlchemy)
Database	PostgreSQL
Visualization	Metabase
Data Storage	CSV (Raw Data)
Version Control	Git, GitHub

## 📂 Repository Structure
Sales_Insights_Pipeline/
├── src/                → ETL scripts (Extract, Transform, Load)
├── data/               → Raw CSV data files
├── dashboard/          → Dashboard screenshot
├── requirements.txt    → Dependencies
└── README.md           → Project documentation

## 🧠 Learning Highlights

Built a modular ETL pipeline from scratch

Designed a relational data model for analytics

Connected PostgreSQL to a BI tool (Metabase)

Created visually appealing and interactive KPI dashboards

## 🚀 How to Run This Project

#Clone the repo

git clone https://github.com/<your-username>/Sales_Insights_Pipeline.git
cd Sales_Insights_Pipeline


## Install dependencies

pip install -r requirements.txt


#Run the pipeline

python src/data_pipeline.py

Connect Metabase to your PostgreSQL DB and build dashboards.
