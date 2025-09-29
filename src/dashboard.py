import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from src.db import log_intake, get_intake_history
from src.agent import WaterIntakeAgent

st.set_page_config(page_title="AI Water Tracker", layout="centered")

# Keep agent in session
if "agent" not in st.session_state:
    st.session_state.agent = WaterIntakeAgent()

if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False

# Welcome screen
if not st.session_state.tracker_started:
    st.title("Welcome to AI Water Tracker")
    st.markdown(
        """
        Track your daily hydration with the help of AI.
        """
    )
    if st.button("Start Tracking"):
        st.session_state.tracker_started = True
        st.rerun()

# Main dashboard
else:
    st.title("AI Water Tracker")

    username = st.text_input("Enter your name:")
    intake = st.number_input("Water intake (ml):", min_value=0, step=100)

    if st.button("Log Intake"):
        if username and intake > 0:
            log_intake(username, intake)
            st.success(f"Logged {intake} ml for {username}")

            # Agent feedback
            feedback = st.session_state.agent.analyze_intake(intake)
            st.info(f"AI Assistant: {feedback}")
        else:
            st.error("Please enter a valid username and intake amount")
    if username:
        history = get_intake_history(username)

        # Ensure DataFrame
        if isinstance(history, pd.DataFrame):
            df = history
        elif isinstance(history, list) and len(history) > 0:
            df = pd.DataFrame(history)
        else:
            df = pd.DataFrame(columns=["timestamp", "intake_ml"])

        if not df.empty:
            st.subheader("Your Intake History")

            # Show table
            st.dataframe(df)

            # Show graph
            fig, ax = plt.subplots()
            ax.plot(df["timestamp"], df["intake_ml"], marker="o")
            ax.set_title("Water Intake Over Time")
            ax.set_xlabel("Time")
            ax.set_ylabel("Intake (ml)")
            plt.xticks(rotation=45)
            st.pyplot(fig)

            # AI summary
            total_today = df["intake_ml"].sum()
            summary = st.session_state.agent.analyze_intake(total_today)
            st.success(f"Daily Summary: {summary}")
        else:
            st.warning("No intake history found. Start logging your water intake.")
