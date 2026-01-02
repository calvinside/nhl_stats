# -*- coding: utf-8 -*-


import requests
import json
import numpy
import pandas as pd
import streamlit as st
from matplotlib import pyplot as plt
import numpy as np
import io
#from datetime import datetime, timedelta


st.set_page_config(layout="wide")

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



league_stats_table = pd.DataFrame(
      {
      "Team": league_stats["teamName.default"],
      "Win%": league_stats["winPctg"],
      "RegWin%": league_stats["regulationWinPctg"],
      "GF": league_stats["goalFor"],
      "GA": league_stats["goalAgainst"],
      "GD": league_stats["goalDifferential"]
      }
    )




with st.container(border=True):   
                st.line_chart(
                league_stats_table,
                 y=["Win%"], 
                 x="Team",
                 height=600
                )



conference = league_stats["conferenceName"]
aggregation_functions = {"goalFor": 'sum'}
conference_aggregated = league_stats.groupby(conference).aggregate(aggregation_functions)

division = league_stats["divisionName"]
aggregation_functions = {"goalFor": 'sum'}
division_aggregated = league_stats.groupby(division).aggregate(aggregation_functions)
  
with st.container(border=True):  
                st.line_chart(
                    league_stats_table,
                y=["GF", "GA"],
                x="Team",
                height=600
                )
with st.container(border=True):  
                st.area_chart(
                    league_stats_table,
                y=["GD"],
                x="Team",
                height=600
                )

col1, col2= st.columns(2)         
with col1:
            with st.container(border=True):  
                st.line_chart(
                    conference_aggregated,
                y=["goalFor"]
                )

with col2:
            with st.container(border=True):  
                st.line_chart(
                    division_aggregated,
                y=["goalFor"]
                
                )