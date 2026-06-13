# 📦 Inventory Forecasting System (FastAPI + PostgreSQL + Streamlit)

## 🧠 Overview

This project is an **inventory forecasting and decision support system** designed to simulate real-world supply chain analytics.

It ingests historical demand data, computes forecasting metrics, and provides an interactive dashboard for analyzing product demand trends and reorder decisions.

The system combines:

- A **FastAPI backend** for data management and forecasting logic  
- A **PostgreSQL database** for persistent storage  
- A **Streamlit dashboard** for analytics and visualization  
- A **rule-based forecasting engine** for inventory decision-making  

---

## 🚀 Key Features

### 📦 Product Management
- Create and manage inventory products
- Store SKU, lead time, current inventory, and unit cost

### 📊 Demand Tracking
- Upload bulk demand history via CSV
- Store time-series demand data per product
- Supports multi-product datasets

### 🔮 Forecast Engine
- Calculates:
  - Average daily demand
  - Safety stock
  - Reorder point
- Generates reorder recommendations based on inventory thresholds

### 📈 Interactive Dashboard
- Product selection via UI
- Demand trend visualization
- KPI metrics (demand, safety stock, reorder point)
- Product comparison view
- Reorder alerts (low stock warnings)

---

## 🏗️ System Architecture

Streamlit Dashboard
        ↓
FastAPI Backend (Business Logic + API)
        ↓
PostgreSQL Database
        ↓
SQLAlchemy ORM + Alembic Migrations

---

## 🛠️ Tech Stack

- **Backend:** FastAPI, Python
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Migrations:** Alembic
- **Frontend:** Streamlit
- **Data Processing:** Pandas
- **API Testing:** Swagger UI (/docs)

---

## 📁 Project Structure

app/
├── api/
├── models/
├── services/
├── database/
├── main.py
dashboard/
data/
alembic/

---

## 🔌 API Endpoints

### 📦 Products
- POST /products/
- GET /products/

### 📊 Demand
- POST /demand/upload
- GET /demand/{product_id}

### 🔮 Forecasting
- GET /forecast/{product_id}

---

## 📊 Forecast Logic

Average Daily Demand:
total demand / number of days

Safety Stock:
ADD × 7 days

Reorder Point:
(ADD × lead time) + safety stock

---

## ⚙️ Setup Instructions

1. Clone repo
2. Create venv
3. Install requirements
4. Configure .env
5. Run migrations
6. Start FastAPI
7. Start Streamlit

---


## ⚙️ Example Use Case

1. Create multiple inventory products
2. Upload historical demand data via CSV
3. System calculates demand trends
4. Forecast engine computes reorder thresholds
5. Dashboard visualizes inventory health and risk