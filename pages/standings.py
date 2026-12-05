    
import requests
import json
import pandas as pd
import streamlit as st

# Assuming selected_team is already defined and loaded
# selected_team = pd.DataFrame(...)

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

# Create tabs and select the first one by default
tabs = st.tabs(["League Standings", "Conference Standings", "Division Standings"])
selected_tab = tabs[0]  # Select the first tab

with selected_tab:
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

with tabs[1]:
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
            conference_west.loc[standings_table['conferenceName'] == "Western"],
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

with tabs[2]:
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
        st.header("Atlanttic Division")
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
            division_metropolitan.loc[standings_table['divisionName'] == "Metropolitan"],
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
            division_central.loc[standings_table['divisionName'] == "Central"],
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
            division_pacific.loc[standings_table['divisionName'] == "Pacific"],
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
