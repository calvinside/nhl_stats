# -*- coding: utf-8 -*-

import requests
import json
import numpy
import pandas as pd
import streamlit as st
from matplotlib import pyplot as plt
from datetime import datetime, timedelta


st.set_page_config(layout="wide")

st.markdown("""
    <style>
    [data-testid="stMetric"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] > div,
    [data-testid="stMetricValue"],
    [data-testid="stMetricDelta"],
    [data-testid="stSubheader"],
    [data-testid="stSubheader"] h3 {
        width: fit-content !important;
        margin: 0 auto !important;
        justify-content: center !important;
        text-align: center !important;
    }
    /* Keep the 6 score columns side-by-side on mobile */
    [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stHorizontalBlock"] {
        flex-wrap: nowrap !important;
        align-items: center;
    }
    [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stColumn"],
    [data-testid="stVerticalBlockBorderWrapper"] [data-testid="column"] {
        min-width: 0 !important;
        text-align: center;
    }
    @media (max-width: 640px) {
        [data-testid="stVerticalBlockBorderWrapper"] h3 {
            font-size: 0.9rem !important;
        }
    }
    </style>
""", unsafe_allow_html=True)

date_select = st.date_input("Select a date", datetime.now() - timedelta(days=1))

date = date_select.strftime('%Y-%m-%d')

get_played_games_url = "https://api-web.nhle.com/v1/score/"+date

headers = {
    "accept": "*/*",
}


api_response = requests.get(get_played_games_url, headers=headers)

live_games = api_response.json()

game_data = live_games["games"]



for i in range(len(game_data)):
    with st.container(border=True):
        col1, col2, col3, col4, col5, col6 = st.columns([0.10, 0.30, 0.10, 0.10, 0.30, 0.10])
        with col1:
            st.image(game_data[i]["homeTeam"]["logo"], width=48)

        with col2:
            st.subheader(game_data[i]["homeTeam"]["name"]["default"])

        with col3:
            st.subheader(game_data[i]["homeTeam"].get("score", "-"))

        with col4:
            st.subheader(game_data[i]["awayTeam"].get("score", "-"))

        with col5:
            st.subheader(game_data[i]["awayTeam"]["name"]["default"])

        with col6:
            st.image(game_data[i]["awayTeam"]["logo"], width=48)



