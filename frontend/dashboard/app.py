import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


# ---------------------------
# Page Configuration
# ---------------------------

st.set_page_config(
    page_title="CyberGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# ---------------------------
# Styling
# ---------------------------

st.markdown(
"""
<style>

[data-testid="stAppViewContainer"] {
    background-color: #0b1220;
}

h1 {
    color: #00ffcc;
    text-align: center;
}

h2, h3 {
    color: white;
}

.card {
    background-color: #111827;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}

.label {
    color: #9ca3af;
    font-size: 18px;
}

.value {
    color: #00ffcc;
    font-size: 30px;
    font-weight: bold;
}

</style>
""",
unsafe_allow_html=True
)


# ---------------------------
# Header
# ---------------------------

st.title("🛡 CyberGuard AI")

st.write(
    "AI Powered Cyber Threat Detection & Security Operations Center"
)

st.divider()


# ---------------------------
# API
# ---------------------------

API_URL = "http://127.0.0.1:8000/detect"



# ---------------------------
# Sidebar
# ---------------------------

st.sidebar.title("⚡ Traffic Analyzer")


duration = st.sidebar.number_input(
    "Duration",
    value=40
)


packet_count = st.sidebar.number_input(
    "Packet Count",
    value=9000
)


byte_count = st.sidebar.number_input(
    "Byte Count",
    value=2000000
)


failed_login = st.sidebar.number_input(
    "Failed Login Attempts",
    value=100
)


port = st.sidebar.number_input(
    "Port",
    value=23
)


features = [
    duration,
    packet_count,
    byte_count,
    failed_login,
    port
]


analyze = st.sidebar.button(
    "🚨 Analyze Threat"
)



# ---------------------------
# Detection
# ---------------------------

if analyze:

    try:

        response = requests.post(
            API_URL,
            json={
                "features": features
            },
            timeout=10
        )


        if response.status_code == 200:

            result = response.json()


            attack = result["attack_type"]

            confidence = result["confidence"]

            risk = result["risk_level"]


            # FIX: Convert decimal safely

            confidence_value = float(
                str(confidence).replace("%","")
            )



            # ---------------------------
            # Cards
            # ---------------------------

            col1, col2, col3 = st.columns(3)


            with col1:

                st.markdown(
                f"""
                <div class="card">

                <div class="label">
                Attack Type
                </div>

                <div class="value">
                {attack}
                </div>

                </div>
                """,
                unsafe_allow_html=True
                )



            with col2:

                st.markdown(
                f"""
                <div class="card">

                <div class="label">
                Confidence
                </div>

                <div class="value">
                {confidence}
                </div>

                </div>
                """,
                unsafe_allow_html=True
                )



            with col3:

                emoji = "🚨" if risk == "HIGH" else "✅"


                st.markdown(
                f"""
                <div class="card">

                <div class="label">
                Risk Level
                </div>

                <div class="value">
                {emoji} {risk}
                </div>

                </div>
                """,
                unsafe_allow_html=True
                )



            st.divider()



            # ---------------------------
            # Gauge
            # ---------------------------

            st.subheader(
                "Threat Score"
            )


            gauge = go.Figure(
                go.Indicator(

                    mode="gauge+number",

                    value=confidence_value,

                    title={
                        "text":
                        "AI Confidence %"
                    },

                    gauge={
                        "axis":{
                            "range":[0,100]
                        }
                    }
                )
            )


            st.plotly_chart(
                gauge,
                use_container_width=True
            )



            # ---------------------------
            # Threat Chart
            # ---------------------------

            st.subheader(
                "Threat Probability"
            )


            chart_data = pd.DataFrame({

                "Category":[
                    "Normal",
                    "Threat"
                ],

                "Score":[

                    100 - confidence_value,

                    confidence_value

                ]

            })


            fig = px.bar(

                chart_data,

                x="Category",

                y="Score",

                title="Network Risk Distribution"

            )


            st.plotly_chart(
                fig,
                use_container_width=True
            )



            # ---------------------------
            # Explanation
            # ---------------------------

            st.subheader(
                "🤖 AI Security Report"
            )


            st.info(
f"""
CyberGuard AI Analysis:

Attack Type:
{attack}

Confidence:
{confidence}

Risk:
{risk}


Analysis:

✓ Network traffic inspected

✓ Machine learning classification completed

✓ Anomaly detection performed


Recommended Action:

Investigate suspicious traffic sources
and monitor network activity.
"""
            )



        else:

            st.error(
                "API returned an error"
            )


    except requests.exceptions.ConnectionError:

        st.error(
"""
❌ FastAPI server is not running.

Start it using:

uvicorn backend.api:app --reload
"""
        )



else:

    st.info(
        "👈 Enter network details and click Analyze Threat"
    )