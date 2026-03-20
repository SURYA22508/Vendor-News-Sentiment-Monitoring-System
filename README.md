# Vendor-News-Sentiment-Monitoring-System

# 📰 Vendor News Sentiment Monitoring System

Over the past few days, I developed a project that analyzes news data and provides sentiment insights for different vendors through an end-to-end data pipeline.

---

## 🚀 What it does

- Categorizes vendors into structured groups  
- Automatically collects news data from multiple sources using Selenium  
- Filters and extracts relevant content  
- Performs sentiment analysis (Positive, Neutral, Negative)  
- Stores processed data in Supabase  
- Displays results through an interactive Streamlit dashboard  

---

## 🏗 Architecture

1. **Data Collection** → Fetch vendor-specific news from multiple sources  
2. **Processing** → Clean and filter relevant textual content  
3. **Analysis** → Generate sentiment score and classification  
4. **Storage** → Store processed data in Supabase  
5. **Visualization** → Interactive dashboard using Streamlit  

---

## 🛠 Tech Stack

- **Frontend**: Streamlit  
- **Backend**: Python  
- **Database**: Supabase  
- **Automation**: Selenium  
- **Libraries**: Pandas, Matplotlib  

---

## 🗄 Database Schema

| Column | Description |
|--------|------------|
| Name | Vendor name |
| Text | Original news |
| Time | Timestamp |
| Link | Source URL |
| processed_text | Cleaned text |
| Score | Sentiment score (-1 to +1) |
| Result | Sentiment label |

---

## 📊 Key Highlights

- Built a complete **end-to-end data pipeline**
- Automated data collection using **web scraping**
- Implemented **sentiment analysis for real-world data**
- Integrated **cloud database (Supabase)**
- Developed an **interactive dashboard with filtering capabilities**

---
<img width="1853" height="1023" alt="Screenshot 2026-03-20 122645" src="https://github.com/user-attachments/assets/57e10809-771c-45b8-a137-cb83e2f3cf07" />

## ▶️ Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
