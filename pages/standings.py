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

standings = api_response.json()

standings_formattted = pd.json_normalize(standings["standings"])

standings_table = pd.DataFrame(
    standings_formattted
)

pic =  standings_table["teamLogo"]
team_name = standings_table["teamName.default"]


left, middle, right = st.columns(3)
if left.button("League Standings", use_container_width=True):
    league = pd.DataFrame(
    {
    "Logo": pic,
    "Team": team_name,
    "GP": standings_table["gamesPlayed"],
    "W": standings_table["wins"],
    "L": standings_table["losses"],
    "OTL": standings_table["otLosses"],
    "PTS": standings_table["points"],
    "GF": standings_table["goalFor"],
    "GA": standings_table["goalAgainst"],
    "Diff": standings_table["goalDifferential"]
    }
    )
    with st.container(border=True):
        st.header("League Standings")
        st.dataframe(
            league,
            column_config={
                "Logo": st.column_config.ImageColumn(
                    "Logo", help="Streamlit app preview screenshots"
                ),
                "GP": {"alignment": "center"},
                "W": {"alignment": "center"},
                "L": {"alignment": "center"},
                "OTL": {"alignment": "center"},
                "PTS": {"alignment": "center"},
                "GF": {"alignment": "center"},
                "GA": {"alignment": "center"},
                "Diff": {"alignment": "center"}
            },
            use_container_width=True,
            height=1200, 
            hide_index=True

        )



if middle.button("Conference Standings", use_container_width=True):
    conference_east = pd.DataFrame(
    {
    "Logo": pic,
    "Team": team_name,
    "GP": standings_table["gamesPlayed"],
    "W": standings_table["wins"],
    "L": standings_table["losses"],
    "OTL": standings_table["otLosses"],
    "PTS": standings_table["points"],
    "GF": standings_table["goalFor"],
    "GA": standings_table["goalAgainst"],
    "Diff": standings_table["goalDifferential"]
    }
    )
    with st.container(border=True):
        st.header("Eastern Conference")
        st.dataframe(
            conference_east.loc[standings_table['conferenceName'] == "Eastern"],
            column_config={
                "Logo": st.column_config.ImageColumn(
                    "Logo", help="Streamlit app preview screenshots"
                ),
                "GP": {"alignment": "center"},
                "W": {"alignment": "center"},
                "L": {"alignment": "center"},
                "OTL": {"alignment": "center"},
                "PTS": {"alignment": "center"},
                "GF": {"alignment": "center"},
                "GA": {"alignment": "center"},
                "Diff": {"alignment": "center"}
            },
        
            use_container_width=True,
            height=600, 
            hide_index=True

        )
    conference_west = pd.DataFrame(
    {
    "Logo": pic,
    "Team": team_name,
    "GP": standings_table["gamesPlayed"],
    "W": standings_table["wins"],
    "L": standings_table["losses"],
    "OTL": standings_table["otLosses"],
    "PTS": standings_table["points"],
    "GF": standings_table["goalFor"],
    "GA": standings_table["goalAgainst"],
    "Diff": standings_table["goalDifferential"]
    }
    )
    with st.container(border=True):
        st.header("Western Conference")
        st.dataframe(
                conference_east.loc[standings_table['conferenceName'] == "Western"],
            column_config={
                "Logo": st.column_config.ImageColumn(
                    "Logo", help="Streamlit app preview screenshots"
                ),
                "GP": {"alignment": "center"},
                "W": {"alignment": "center"},
                "L": {"alignment": "center"},
                "OTL": {"alignment": "center"},
                "PTS": {"alignment": "center"},
                "GF": {"alignment": "center"},
                "GA": {"alignment": "center"},
                "Diff": {"alignment": "center"}
            },
            use_container_width=True,
            height=600, 
            hide_index=True

        )



if right.button("Division Standings", use_container_width=True):
    division_atlantic = pd.DataFrame(
    {
    "Logo": pic,
    "Team": team_name,
    "GP": standings_table["gamesPlayed"],
    "W": standings_table["wins"],
    "L": standings_table["losses"],
    "OTL": standings_table["otLosses"],
    "PTS": standings_table["points"],
    "GF": standings_table["goalFor"],
    "GA": standings_table["goalAgainst"],
    "Diff": standings_table["goalDifferential"]
    }
    )
    with st.container(border=True):
        st.header("Atlantic Division")
        st.dataframe(
            division_atlantic.loc[standings_table['divisionName'] == "Atlantic"],
            column_config={
                "Logo": st.column_config.ImageColumn(
                    "Logo", help="Streamlit app preview screenshots"
                ),
                "GP": {"alignment": "center"},
                "W": {"alignment": "center"},
                "L": {"alignment": "center"},
                "OTL": {"alignment": "center"},
                "PTS": {"alignment": "center"},
                "GF": {"alignment": "center"},
                "GA": {"alignment": "center"},
                "Diff": {"alignment": "center"}

            },
            use_container_width=True,
            height=325, 
            hide_index=True

        )
    division_metropolitan = pd.DataFrame(
    {
    "Logo": pic,
    "Team": team_name,
    "GP": standings_table["gamesPlayed"],
    "W": standings_table["wins"],
    "L": standings_table["losses"],
    "OTL": standings_table["otLosses"],
    "PTS": standings_table["points"],
    "GF": standings_table["goalFor"],
    "GA": standings_table["goalAgainst"],
    "Diff": standings_table["goalDifferential"]
    }
    )
    with st.container(border=True):
        st.header("Metro Division")
        st.dataframe(
            division_atlantic.loc[standings_table['divisionName'] == "Metropolitan"],
            column_config={
                "Logo": st.column_config.ImageColumn(
                    "Logo", help="Streamlit app preview screenshots"
                ),
                "GP": {"alignment": "center"},
                "W": {"alignment": "center"},
                "L": {"alignment": "center"},
                "OTL": {"alignment": "center"},
                "PTS": {"alignment": "center"},
                "GF": {"alignment": "center"},
                "GA": {"alignment": "center"},
                "Diff": {"alignment": "center"}
            },
        
            use_container_width=True,
            height=325, 
            hide_index=True

        )
    division_central = pd.DataFrame(
    {
    "Logo": pic,
    "Team": team_name,
    "GP": standings_table["gamesPlayed"],
    "W": standings_table["wins"],
    "L": standings_table["losses"],
    "OTL": standings_table["otLosses"],
    "PTS": standings_table["points"],
    "GF": standings_table["goalFor"],
    "GA": standings_table["goalAgainst"],
    "Diff": standings_table["goalDifferential"]
    }
    )
    with st.container(border=True):
        st.header("Central Division")
        st.dataframe(
            division_atlantic.loc[standings_table['divisionName'] == "Central"],
            column_config={
                "Logo": st.column_config.ImageColumn(
                    "Logo", help="Streamlit app preview screenshots"
                ),
                "GP": {"alignment": "center"},
                "W": {"alignment": "center"},
                "L": {"alignment": "center"},
                "OTL": {"alignment": "center"},
                "PTS": {"alignment": "center"},
                "GF": {"alignment": "center"},
                "GA": {"alignment": "center"},
                "Diff": {"alignment": "center"}
            },
        
            use_container_width=True,
            height=325, 
            hide_index=True

        )
    division_pacific = pd.DataFrame(
    {
    "Logo": pic,
    "Team": team_name,
    "GP": standings_table["gamesPlayed"],
    "W": standings_table["wins"],
    "L": standings_table["losses"],
    "OTL": standings_table["otLosses"],
    "PTS": standings_table["points"],
    "GF": standings_table["goalFor"],
    "GA": standings_table["goalAgainst"],
    "Diff": standings_table["goalDifferential"]
    }
    )
    with st.container(border=True):
        st.header("Pacific Division")
        st.dataframe(
            division_atlantic.loc[standings_table['divisionName'] == "Pacific"],
            column_config={
                "Logo": st.column_config.ImageColumn(
                    "Logo", help="Streamlit app preview screenshots"
                ),
                "GP": {"alignment": "center"},
                "W": {"alignment": "center"},
                "L": {"alignment": "center"},
                "OTL": {"alignment": "center"},
                "PTS": {"alignment": "center"},
                "GF": {"alignment": "center"},
                "GA": {"alignment": "center"},
                "Diff": {"alignment": "center"}
            },
        
            use_container_width=True,
            height=325, 
            hide_index=True

        )
#roster_data_forwards = raw_table

#for i in range(len(roster_data_forwards)):
#        with st.container(border=True):
#            col1, col2 = st.columns([0.09,0.91])
#            with col1:
#                st.empty()
#                st.image(roster_data_forwards[i]["headshot"], caption="", use_column_width="always")
#            with col2:
#                st.subheader(roster_data_forwards[i]["firstName"]["default"] + " " + (roster_data_forwards[i]["lastName"]["default"]))
#                col1, col2, col3, col4, col5, col6 = st.columns(6)
#                with col1:
#                    st.markdown("**Position**")
#                    st.markdown(roster_data_forwards[i]["positionCode"])
#                with col2:
#                    st.markdown("**Shoots**")
#                    st.markdown(roster_data_forwards[i]["shootsCatches"])
#
#                with col3:
#                    st.markdown("**Height (cm)**")
#                    st.markdown(roster_data_forwards[i]["heightInCentimeters"])
#                with col4:
#                    st.markdown("**Weight (kg)**")
#                    st.markdown(roster_data_forwards[i]["weightInKilograms"])
#                    
#                with col5:
#                    st.markdown("**Birthda**y")
#                    st.markdown(roster_data_forwards[i]["birthDate"])  
#                with col6:
#                    st.markdown("**Country**")
#                    st.markdown(roster_data_forwards[i]["birthCountry"])

                