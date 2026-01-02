# -*- coding: utf-8 -*-


import requests
import json
import numpy
import pandas as pd
import streamlit as st
from matplotlib import pyplot as plt
import numpy as np
import io
import statistics
import matplotlib.pyplot as plt

#from datetime import datetime, timedelta


st.set_page_config(layout="wide")

col1, col2 = st.columns([0.90,0.10])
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
    st.image(team_logo, caption="", use_column_width="always")

get_standings_url = "https://api-web.nhle.com/v1/standings/now"

headers = {
    "accept": "*/*",
}

api_response = requests.get(get_standings_url, headers=headers)

standings = api_response.json()

standings_formattted = pd.json_normalize(standings["standings"])

standings_table = pd.DataFrame(
    standings_formattted
)

pic =  standings_table["teamLogo"]
team_name = standings_table["teamName.default"]

selected_team = standings_table.loc[standings_table['teamAbbrev.default'] == team]

#league average
league_average_gamesPlayed = statistics.mean(standings_table["gamesPlayed"])
league_average_wins = statistics.mean(standings_table["wins"])
league_average_losses = statistics.mean(standings_table["losses"])
league_average_winPctg = statistics.mean(standings_table["winPctg"])
league_average_points = statistics.mean(standings_table["points"])
league_average_goalFor = statistics.mean(standings_table["goalFor"])
league_average_goalAgainst = statistics.mean(standings_table["goalAgainst"])
league_average_goalDifferential = statistics.mean(standings_table["goalDifferential"])

#team stats
team_games_played = selected_team["gamesPlayed"]
team_wins = selected_team["wins"]
team_losses = selected_team["losses"]
team_winPctg = selected_team["winPctg"]
team_points = selected_team["points"]
team_goalFor = selected_team["goalFor"]
team_goalAgainst = selected_team["goalAgainst"]
team_goalDifferential = selected_team["goalDifferential"]

#calculating the delta
gamesPlayed_delta = (int(team_games_played) - int(league_average_gamesPlayed))
wins_delta = (int(team_wins) - int(league_average_wins))
losses_delta = (int(team_losses) - int(league_average_losses))
winPctg_delta = round(((float(team_winPctg) - float(league_average_winPctg)) * 100), 2)
points_delta = (int(team_points) - int(league_average_points))
goalFor_delta = (int(team_goalFor) - int(league_average_goalFor))
goalAgainst_delta = (int(team_goalAgainst) - int(league_average_goalAgainst))
goalDifferential_delta = (int(team_goalDifferential) - int(league_average_goalDifferential))


 
with st.container(border=True):
            st.subheader("Season Stats")
            col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)
            with col1:
                st.metric("Games Played", selected_team["gamesPlayed"], delta=gamesPlayed_delta, delta_color="normal")
            with col2:
                st.metric("Wins", selected_team["wins"], delta=wins_delta, delta_color="normal")
            with col3:
                st.metric("Losses", selected_team["losses"], delta=losses_delta, delta_color="normal")
            with col4:
                st.metric("Win %", round((selected_team["winPctg"] * 100), 2), delta=winPctg_delta, delta_color="normal")
            with col5:
                st.metric("Points", selected_team["points"], delta=points_delta, delta_color="normal")
            with col6:
                st.metric("Goals For", selected_team["goalFor"], delta=goalFor_delta, delta_color="normal")
            with col7:
                st.metric("Goals Against", selected_team["goalAgainst"], delta=goalAgainst_delta, delta_color="normal")
            with col8:
                st.metric("Goals Diff", selected_team["goalDifferential"], delta=goalDifferential_delta, delta_color="normal")



#Home Record
            
#league home record
league_average_home_gamesPlayed = statistics.mean(standings_table["homeGamesPlayed"])
league_average_home_wins = statistics.mean(standings_table["homeWins"])
league_average_home_losses = statistics.mean(standings_table["homeLosses"])
league_average_home_points = statistics.mean(standings_table["homePoints"])
league_average_home_goalFor = statistics.mean(standings_table["homeGoalsFor"])
league_average_home_goalAgainst = statistics.mean(standings_table["homeGoalsAgainst"])
league_average_home_goalDifferential = statistics.mean(standings_table["homeGoalDifferential"])

#calculating league home win percentage
league_home_win_percentage = round(league_average_home_wins / league_average_home_gamesPlayed * 100)

#team home record
home_team_games_played = selected_team["homeGamesPlayed"]
home_team_wins = selected_team["homeWins"]
home_team_losses = selected_team["homeLosses"]
home_team_points = selected_team["homePoints"]
home_team_goalFor = selected_team["homeGoalsFor"]
home_team_goalAgainst = selected_team["homeGoalsAgainst"]
home_team_goalDifferential = selected_team["homeGoalDifferential"]

#calculating team home win percentage
home_win_percentage = round(home_team_wins / home_team_games_played * 100)

#calculating the delta
home_gamesPlayed_delta = (int(team_games_played) - int(league_average_gamesPlayed))
home_wins_delta = (int(team_wins) - int(league_average_wins))
home_losses_delta = (int(team_losses) - int(league_average_losses))
home_winPctg_delta = round(((float(home_win_percentage) - float(league_home_win_percentage))), 2)
home_points_delta = (int(team_points) - int(league_average_points))
home_goalFor_delta = (int(team_goalFor) - int(league_average_goalFor))
home_goalAgainst_delta = (int(team_goalAgainst) - int(league_average_goalAgainst))
home_goalDifferential_delta = (int(team_goalDifferential) - int(league_average_goalDifferential))
           
with st.container(border=True):
            st.subheader("Home Stats")
            col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)
            with col1:
                st.metric("Games Played", selected_team["homeGamesPlayed"], delta=home_gamesPlayed_delta, delta_color="normal")
            with col2:
                st.metric("Wins", selected_team["homeWins"], delta=home_wins_delta, delta_color="normal")
            with col3:
                st.metric("Losses", selected_team["homeLosses"], delta=home_losses_delta, delta_color="normal")
            with col4:
                st.metric("Win %", round((home_win_percentage), 2), delta=home_winPctg_delta, delta_color="normal")
            with col5:
                st.metric("Points", selected_team["homePoints"], delta=home_points_delta, delta_color="normal")
            with col6:
                st.metric("Goals For", selected_team["homeGoalsFor"], delta=home_goalFor_delta, delta_color="normal")
            with col7:
                st.metric("Goals Against", selected_team["homeGoalsAgainst"], delta=home_goalAgainst_delta, delta_color="normal")
            with col8:
                st.metric("Goals Diff", selected_team["homeGoalDifferential"], delta=home_goalDifferential_delta, delta_color="normal")



#Road Record
            
#league road record
league_average_road_gamesPlayed = statistics.mean(standings_table["roadGamesPlayed"])
league_average_road_wins = statistics.mean(standings_table["roadWins"])
league_average_road_losses = statistics.mean(standings_table["roadLosses"])
league_average_road_points = statistics.mean(standings_table["roadPoints"])
league_average_road_goalFor = statistics.mean(standings_table["roadGoalsFor"])
league_average_road_goalAgainst = statistics.mean(standings_table["roadGoalsAgainst"])
league_average_road_goalDifferential = statistics.mean(standings_table["roadGoalDifferential"])

#calculating league road win percentage
league_road_win_percentage = round(league_average_road_wins / league_average_road_gamesPlayed * 100)

#team road record
road_team_games_played = selected_team["roadGamesPlayed"]
road_team_wins = selected_team["roadWins"]
road_team_losses = selected_team["roadLosses"]
road_team_points = selected_team["roadPoints"]
road_team_goalFor = selected_team["roadGoalsFor"]
road_team_goalAgainst = selected_team["roadGoalsAgainst"]
road_team_goalDifferential = selected_team["roadGoalDifferential"]

#calculating team road win percentage
road_win_percentage = round(road_team_wins / road_team_games_played * 100)

#calculating the delta
road_gamesPlayed_delta = (int(team_games_played) - int(league_average_gamesPlayed))
road_wins_delta = (int(team_wins) - int(league_average_wins))
road_losses_delta = (int(team_losses) - int(league_average_losses))
road_winPctg_delta = round(((float(road_win_percentage) - float(league_road_win_percentage))), 2)
road_points_delta = (int(team_points) - int(league_average_points))
road_goalFor_delta = (int(team_goalFor) - int(league_average_goalFor))
road_goalAgainst_delta = (int(team_goalAgainst) - int(league_average_goalAgainst))
road_goalDifferential_delta = (int(team_goalDifferential) - int(league_average_goalDifferential))
           
with st.container(border=True):
            st.subheader("Road Stats")
            col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)
            with col1:
                st.metric("Games Played", selected_team["roadGamesPlayed"], delta=road_gamesPlayed_delta, delta_color="normal")
            with col2:
                st.metric("Wins", selected_team["roadWins"], delta=road_wins_delta, delta_color="normal")
            with col3:
                st.metric("Losses", selected_team["roadLosses"], delta=road_losses_delta, delta_color="normal")
            with col4:
                st.metric("Win %", round((road_win_percentage), 2), delta=road_winPctg_delta, delta_color="normal")
            with col5:
                st.metric("Points", selected_team["roadPoints"], delta=road_points_delta, delta_color="normal")
            with col6:
                st.metric("Goals For", selected_team["roadGoalsFor"], delta=road_goalFor_delta, delta_color="normal")
            with col7:
                st.metric("Goals Against", selected_team["roadGoalsAgainst"], delta=road_goalAgainst_delta, delta_color="normal")
            with col8:
                st.metric("Goals Diff", selected_team["roadGoalDifferential"], delta=road_goalDifferential_delta, delta_color="normal")


col1, col2, col3, col4= st.columns(4)
with col1:
    with st.container(border=True):   
                # Sample data
                pie = {'Category': ['Home', 'Road'], 'Values': [home_team_games_played, road_team_games_played]}
                df = pd.DataFrame(pie)

                st.subheader("Games Home vs Road")

                # Plotting the pie chart
                fig, ax = plt.subplots()
                ax.pie(df['Values'], labels=df['Category'], autopct='%1.1f%%', startangle=90)
                ax.axis('equal') # Ensures the pie is drawn as a circle

                st.pyplot(fig)

with col2:
    with st.container(border=True):   
                # Sample data
                pie = {'Category': ['Home', 'Road'], 'Values': [home_team_wins, road_team_wins]}
                df = pd.DataFrame(pie)

                st.subheader("Wins Home vs Road")

                # Plotting the pie chart
                fig, ax = plt.subplots()
                ax.pie(df['Values'], labels=df['Category'], autopct='%1.1f%%', startangle=90)
                ax.axis('equal') # Ensures the pie is drawn as a circle

                st.pyplot(fig)

with col3:
    with st.container(border=True):   
                # Sample data
                pie = {'Category': ['Home', 'Road'], 'Values': [home_team_games_played, road_team_games_played]}
                df = pd.DataFrame(pie)

                st.subheader("Games Home vs Road")

                # Plotting the pie chart
                fig, ax = plt.subplots()
                ax.pie(df['Values'], labels=df['Category'], autopct='%1.1f%%', startangle=90)
                ax.axis('equal') # Ensures the pie is drawn as a circle

                st.pyplot(fig)

with col4:
    with st.container(border=True):   
                # Sample data
                pie = {'Category': ['Home', 'Road'], 'Values': [home_team_games_played, road_team_games_played]}
                df = pd.DataFrame(pie)

                st.subheader("Games Home vs Road")

                # Plotting the pie chart
                fig, ax = plt.subplots()
                ax.pie(df['Values'], labels=df['Category'], autopct='%1.1f%%', startangle=90)
                ax.axis('equal') # Ensures the pie is drawn as a circle

                st.pyplot(fig)