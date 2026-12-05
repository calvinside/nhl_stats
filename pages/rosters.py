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

st.markdown("Select your Team")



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




get_roster_url = "https://api-web.nhle.com/v1/roster/" + team + "/current"

headers = {
    "accept": "*/*",
}

api_response = requests.get(get_roster_url, headers=headers)

roster = api_response.json()

raw_table_forwards = roster["forwards"]
raw_table_defensemen = roster["defensemen"]
raw_table_goalies = roster["goalies"]

roster_table = pd.DataFrame(
    raw_table_forwards + raw_table_defensemen + raw_table_goalies
)

first = pd.json_normalize(roster_table["firstName"])
last = pd.json_normalize(roster_table["lastName"])
pic =  roster_table["headshot"]
wears =roster_table["sweaterNumber"]
pos = roster_table["positionCode"]
shoots = roster_table["shootsCatches"]
dob = roster_table["birthDate"]
country = roster_table["birthCountry"]
city = pd.json_normalize(roster_table["birthCity"])
height_inches = roster_table["heightInInches"]
height_cm = roster_table["heightInCentimeters"]
weight_pounds = roster_table["weightInPounds"]
weight_kg = roster_table["weightInKilograms"]

roster = pd.DataFrame(
    {
    "Headshot": pic,
    "Name": first["default"],
    "Surname": last["default"],
    "Wears": wears,
    "Position": pos,
    "Shoots": shoots,
    "Birthday": dob,
    "Country": country,
    "City": city["default"],
    "Height(inches)": height_inches,
    "Height(Cm)": height_cm,
    "Weight(pounds)": weight_pounds, 
    "Weight(kg)": weight_kg
    }
)


#first = pd.json_normalize(roster_table["firstName"])
#last = pd.json_normalize(roster_table["lastName"])
with st.container(border=True):

    st.dataframe(
        roster,
        column_config={
            "Headshot": st.column_config.ImageColumn(
                "Headshot", help="Streamlit app preview screenshots",         
                ),
        },
        use_container_width=True,
        height=1000
        )

                