# -*- coding: utf-8 -*-

import requests
import json
import numpy
import pandas as pd
import streamlit as st
from matplotlib import pyplot as plt
import numpy as np
import io
st.set_page_config(layout="wide")

st.markdown("""
    <style>
    [data-testid="stMetric"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] > div,
    [data-testid="stMetricValue"],
    [data-testid="stMetricDelta"] {
        width: fit-content !important;
        margin: 0 auto !important;
        justify-content: center !important;
        text-align: center !important;
    }
    </style>
""", unsafe_allow_html=True)


st.title("NHL Stats (WIP) 🏒")

get_standings_url = "https://api-web.nhle.com/v1/standings/now"

headers = {
    "accept": "*/*",
}

api_response = requests.get(get_standings_url, headers=headers)

stats = api_response.json()

stats_formattted = pd.json_normalize(stats["standings"])

league_stats = pd.DataFrame(
    stats_formattted
)

total_nhl_goals = int(league_stats["goalFor"].sum())
total_games_played = int(league_stats["gamesPlayed"].sum())
total_ot_wins = int(league_stats["otLosses"].sum())
total_shoutout_wins = int(league_stats["shootoutWins"].sum())
per_game_average = total_nhl_goals / total_games_played *2



with st.container():
            col1, col2, = st.columns(2)
            with col1:
                with st.container(border=True):
                    st.metric("Total NHL Games", total_games_played)
            with col2:
                with st.container(border=True):
                    st.metric("Total NHL Goals", total_nhl_goals)

with st.container():
            col1, col2, = st.columns(2)
            with col1:
                with st.container(border=True):
                    st.metric("Goals Per Game", f"{per_game_average:.2f}")
            with col2:
                with st.container(border=True):
                    st.metric("Total Shootout Wins", per_game_average)

with st.container():
            col1, col2, = st.columns(2)
            with col1:
                with st.container(border=True):
                    st.metric("Total OT Wins", total_ot_wins)
            with col2:
                with st.container(border=True):
                    st.metric("Total Shootout Wins", total_shoutout_wins)
