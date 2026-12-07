# 🏒 NHL Player Analytics Dashboard

An interactive web dashboard built with **Python** and **Streamlit** that pulls live roster and player performance statistics from the official NHL REST API (`https://nhle.com`).

🔗 **[View Live Interactive Dashboard](https://nhl-stats.streamlit.app/)** *(Replace with your Streamlit Community Cloud URL once deployed)*

---

## 📸 Dashboard Preview

![NHL Player Analytics Dashboard Screenshot](screenshot.png)
*(Tip: Take a screenshot of your running dashboard, save it as `screenshot.png` in your repo folder, and push it so recruiters see a live preview immediately.)*

---

## ✨ Key Features

* **Dynamic Team & Roster Filtering:** Select any of the 32 NHL franchises and filter active rosters by **Forwards**, **Defensemen**, or **Goalies** with automatic team logo rendering.
* **Position-Aware Metrics:** Dynamically switches between skater KPIs (Goals, Assists, Points, +/-, Power Play & Shorthanded Goals) and goalie KPIs (Wins, Losses, Save %, GAA, Shutouts).
* **Multi-Horizon Performance Tracking:** Compares **Current Regular Season**, **Career Regular Season**, and **Career Playoff** statistics side by side.
* **Optimized API Caching:** Uses `@st.cache_data` to cache API responses for 1 hour, ensuring fast load times and preventing rate-limiting.

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Framework:** Streamlit
* **Data Processing:** Pandas
* **Data Source:** NHL Public REST API (`requests`)

---

## 🚀 Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd nhl-player-analytics-dashboard
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Streamlit app:**
   ```bash
   streamlit run app.py
   ```
   *(Update `app.py` above if your main Python file has a different filename.)*

---



