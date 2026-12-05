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

st.markdown("""
    <style>
    [data-testid="stMetric"] {
        width: fit-content;
        margin: auto;
    }
    [data-testid="stMetric"] > div {
        width: fit-content;
        margin: auto;
    }
    [data-testid="stMetric"] label {
        width: fit-content;
        margin: auto;
    }
    </style>
    """, unsafe_allow_html=True) 

#get team start

st.markdown("Select a Player")

col1, col2, col3, col4= st.columns([0.30, 0.30,0.30,0.10])
with col1:
    team = st.selectbox(
        "",
    options=[
        "ANA",
        "BOS",
        "BUF",
        "CAR",
        "CBJ",
        "CGY",
        "CHI",
        "COL",
        "DAL",
        "DET",
        "EDM",
        "FLA",
        "LAK",
        "MIN",
        "MTL",
        "NJD",
        "NSH",
        "NYI",
        "NYR",
        "OTT",
        "PHI",
        "PIT",
        "SEA",
        "SJS",
        "STL",
        "TBL",
        "TOR",
        "UTA",
        "VAN",
        "VGK",
        "WPG",
        "WSH"
    ],
)
    
team_logo = "https://assets.nhle.com/logos/nhl/svg/"+team+"_dark.svg"

with col2:
    player_type = st.selectbox(
    "",
    options=[
        "forwards",
        "defensemen",
        "goalies",
    ],
)
    

get_roster_url = "https://api-web.nhle.com/v1/roster/" + team + "/current"

headers = {
    "accept": "*/*",
}

api_response = requests.get(get_roster_url, headers=headers)

roster = api_response.json()

player_position = roster[player_type]

adjusted_table = pd.DataFrame(
        player_position,
        )

player_firstName = pd.json_normalize(adjusted_table['firstName'])
player_lastName = pd.json_normalize(adjusted_table['lastName'])

final_table = adjusted_table.join(player_firstName + " " + player_lastName)

player_table = pd.DataFrame(
        final_table,
        )
#name = json.dumps(player_table['firstName'], sort_keys=True,
#    indent=4, separators=(',', ': '))
with col3:    
    player = st.selectbox(
        "",
    options=final_table['default'],
)
      

with col4:
    st.image(team_logo, caption="", use_column_width="always")

#get team end

#get player start

#player_id = player_table.query(str('sweaterNumber') == player)['id']
player_id = final_table[final_table['default']== player]['id'].item()
    

#get player end

#get player stats start 

get_player_url = "https://api-web.nhle.com/v1/player/" + str(player_id) + "/landing" 

headers = {
    "accept": "*/*",
}

api_response = requests.get(get_player_url, headers=headers)

player = api_response.json()


seasons = player["seasonTotals"]

season_chart_data = pd.DataFrame(
        seasons,
)

with st.container(border=True):
        col1, col2 = st.columns([0.05, 0.95])
        with col1: 
            st.image(player["headshot"], caption="")
        with col2:    
            st.header(player["firstName"]["default"] + " " + player["lastName"]["default"] + " | #" + str(player.get("sweaterNumber", None)) + " | " + player["currentTeamAbbrev"])


#for i in range(len(roster_data_forwards)):
        with st.container():
            st.subheader("2024/2025 Stats")
            col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)
            with col1:
                with st.container(border=True):
                    st.metric("Games Played", player["featuredStats"]["regularSeason"]["subSeason"]["gamesPlayed"])
            with col2:
                with st.container(border=True):
                    st.metric("Goals", player["featuredStats"]["regularSeason"]["subSeason"]["goals"])
            with col3:
                with st.container(border=True):
                    st.metric("Assists", player["featuredStats"]["regularSeason"]["subSeason"]["assists"])
            with col4:
                with st.container(border=True):
                    st.metric("Points", player["featuredStats"]["regularSeason"]["subSeason"]["points"])
            with col5:
                with st.container(border=True):
                    st.metric("Plus Minus", player["featuredStats"]["regularSeason"]["subSeason"]["plusMinus"])
            with col6:
                with st.container(border=True):
                    st.metric("GW Goals", player["featuredStats"]["regularSeason"]["subSeason"]["gameWinningGoals"])
            with col7:
                with st.container(border=True):
                    st.metric("PP Goals", player["featuredStats"]["regularSeason"]["subSeason"]["powerPlayGoals"])
            with col8:
                with st.container(border=True):
                    st.metric("SH Goals", player["featuredStats"]["regularSeason"]["subSeason"]["shorthandedGoals"])
           
        with st.container():
            st.subheader("Career Regular Seasons Stats")
            col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)
            with col1:
                with st.container(border=True):
                    st.metric("Games Played", player["featuredStats"]["regularSeason"]["career"]["gamesPlayed"])
            with col2:
                with st.container(border=True):
                    st.metric("Goals", player["featuredStats"]["regularSeason"]["career"]["goals"])
            with col3:
                with st.container(border=True):
                    st.metric("Assists", player["featuredStats"]["regularSeason"]["career"]["assists"])
            with col4:
                with st.container(border=True):
                    st.metric("Points", player["featuredStats"]["regularSeason"]["career"]["points"])
            with col5:
                with st.container(border=True):
                    st.metric("Plus Minus", player["featuredStats"]["regularSeason"]["career"]["plusMinus"])
            with col6:
                with st.container(border=True):
                    st.metric("GW Goals", player["featuredStats"]["regularSeason"]["career"]["gameWinningGoals"])
            with col7:
                with st.container(border=True):
                    st.metric("PP Goals", player["featuredStats"]["regularSeason"]["career"]["powerPlayGoals"])
            with col8:
                with st.container(border=True):
                    st.metric("SH Goals", player["featuredStats"]["regularSeason"]["career"]["shorthandedGoals"])

                
        if "playoffs" in player["careerTotals"]:
            with st.container():
                st.subheader("Career Playoff Stats")
                col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)
                with col1:
                    with st.container(border=True):
                            st.metric("Games Played", player["careerTotals"]["playoffs"]["gamesPlayed"])
                with col2:
                    with st.container(border=True):
                            st.metric("Goals", player["careerTotals"]["playoffs"]["goals"])
                with col3:
                    with st.container(border=True):
                            st.metric("Assists", player["careerTotals"]["playoffs"]["assists"])
                with col4:
                    with st.container(border=True):
                            st.metric("Points", player["careerTotals"]["playoffs"]["points"])
                with col5:
                    with st.container(border=True):
                            st.metric("Plus Minus", player["careerTotals"]["playoffs"]["plusMinus"])
                with col6:
                    with st.container(border=True):
                            st.metric("GW Goals", player["careerTotals"]["playoffs"]["gameWinningGoals"])
                with col7:
                    with st.container(border=True):
                            st.metric("PP Goals", player["careerTotals"]["playoffs"]["powerPlayGoals"])
                with col8:
                    with st.container(border=True):
                            st.metric("SH Goals", player["careerTotals"]["playoffs"]["shorthandedGoals"])

#for i in range(len(seasons)):
#    nhl_seasons = seasons[seasons[i]["leagueAbbrev"] == "NHL"]
col1, col2= st.columns(2)

with col1:
    with st.container(border=True):   
                NHL = season_chart_data[season_chart_data["leagueAbbrev"] == "NHL"]

                aggregation_functions = {'goals': 'sum', 'assists': 'sum', 'points': 'sum', 'gamesPlayed': 'sum', 'plusMinus': 'sum' }
                year = (NHL["season"]).astype(str)
                aggregated = NHL.groupby(year).aggregate(aggregation_functions)

                st.line_chart(
                aggregated,
                 y=["goals", "assists"]
                )

with col2:
            with st.container(border=True):  
                st.line_chart(
                aggregated,
                y=["points"],
                color=["#FF0000"]  # Optional
                )

      
col1, col2= st.columns(2)
        
with col1:
            with st.container(border=True):   
                st.line_chart(
                aggregated,
                y=['gamesPlayed']
            )

with col2:
            with st.container(border=True):  
                st.line_chart(
                aggregated,
                y=['plusMinus']
            
            )

        #chart_data = pd.DataFrame(seasons, columns=seasons[i]["season"])
        #st.line_chart(chart_data)
        #get player stats start 
