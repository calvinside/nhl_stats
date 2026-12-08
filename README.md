# 🏒 NHL Player Analytics Dashboard

An interactive web dashboard built with **Python** and **Streamlit** that pulls live roster and player performance statistics from the official NHL REST API (`https://nhle.com`).

🔗 **[View Live Interactive Dashboard](https://nhl-stats.streamlit.app/)** *(Replace with your Streamlit Community Cloud URL once deployed)*

---


## ✨ Key Features

* **Dynamic Team & Roster Filtering:** Select any of the 32 NHL franchises and filter active rosters by **Forwards**, **Defensemen**, or **Goalies** with automatic team logo rendering.
* **Position-Aware Metrics:** Dynamically switches between skater KPIs (Goals, Assists, Points, +/-, Power Play & Shorthanded Goals) and goalie KPIs (Wins, Losses, Save %, GAA, Shutouts).
* **Multi-Horizon Performance Tracking:** Compares **Current Regular Season**, **Career Regular Season**, and **Career Playoff** statistics side by side.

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
   cd nhl_stats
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



