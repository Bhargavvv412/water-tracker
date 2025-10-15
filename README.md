# Water Tracker: AI-Powered Hydration Monitoring

## Overview

This project provides an intelligent water tracking system that leverages AI to provide personalized feedback on your hydration habits. It allows you to log your daily water intake, view your intake history, and receive AI-powered suggestions for improving your hydration. The system consists of a user-friendly web dashboard, an API for programmatic access, and a data layer for persistence.

## Features

*   **Water Intake Logging:** Easily record your daily water intake using the web dashboard or via the API.
*   **User Management:** Track water intake for multiple users.
*   **Intake History:** View your historical water intake data in a table and a line graph.
*   **AI-Powered Feedback:** Receive personalized hydration recommendations and insights from an AI agent.
*   **API Access:** Integrate the water tracking system into other applications using the provided API endpoints.
*   **Data Persistence:**  Water intake data is stored in a MongoDB database for long-term tracking.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/Bhargavvv412/water-tracker.git
    cd water-tracker
    ```

2.  **Create a virtual environment (recommended):**

    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Linux/macOS
    # venv\Scripts\activate  # On Windows
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**

    *   Create a `.env` file in the root directory of the project.
    *   Add the following variables to the `.env` file, replacing the placeholders with your actual values:

        ```
        MONGODB_URI=<your_mongodb_connection_string>
        GEMINI_API_KEY=<your_gemini_api_key>
        ```

    *   **`MONGODB_URI`:** The connection string for your MongoDB database.  You can obtain this from your MongoDB Atlas account or your local MongoDB instance.
    *   **`GEMINI_API_KEY`:** Your Google Gemini API key.  You can obtain this from the Google AI Studio.

5.  **Run the Application:**

    You can run either the dashboard or the API.

    *   **Dashboard:**
        ```bash
        streamlit run dashboard.py
        ```
    *   **API:**
        ```bash
        uvicorn api:app --reload
        ```

## Usage

### Dashboard

1.  Start the dashboard using the command above (`streamlit run dashboard.py`).
2.  Open your web browser and navigate to the address shown in the terminal (usually `http://localhost:8501`).
3.  Enter your name and water intake in milliliters.
4.  Click the "Log Intake" button to record your data.
5.  View your intake history in the table and line graph.
6.  Read the AI-powered feedback and suggestions generated based on your intake.

### API

1.  Start the API using the command above (`uvicorn api:app --reload`).
2.  You can use tools like `curl`, `Postman`, or `Insomnia` to interact with the API endpoints.

    *   **Log Water Intake (POST):**

        ```bash
        curl -X POST -H "Content-Type: application/json" -d '{"user_id": "user123", "intake_ml": 500}' http://localhost:8000/log-intake
        ```

    *   **Get Intake History (GET):**

        ```bash
        curl http://localhost:8000/history/user123
        ```

## File Descriptions

*   **`agent.py`:**
    *   Initializes a Gemini LLM using the API key from environment variables.
    *   Defines the `WaterIntakeAgent` class, responsible for analyzing water intake and generating personalized feedback using the LLM.
    *   The `analyze_intake` method takes the water intake amount as input, constructs a prompt for the LLM, and returns the LLM's generated hydration status and suggestion.

*   **`api.py`:**
    *   Defines API endpoints using FastAPI: `/log-intake` (POST) to record water intake and `/history/{user_id}` (GET) to retrieve water intake history for a specific user.
    *   Handles intake logging, database interaction via `db.py`, and analysis using `WaterIntakeAgent`.

*   **`dashboard.py`:**
    *   Creates an interactive web dashboard using Streamlit.
    *   Allows users to input their name and water intake.
    *   Logs intake to the database using the `log_intake` function from `db.py`.
    *   Retrieves and displays intake history using the `get_intake_history` function from `db.py`.
    *   Provides AI-powered feedback using `WaterIntakeAgent`.

*   **`db.py`:**
    *   Establishes a connection to a MongoDB database.
    *   Defines data models (`User`, `WaterLog`) using MongoEngine.
    *   Implements `log_intake` to log water intake data for users.
    *   Implements `get_intake_history` to retrieve water intake history for a specified user.

*   **`requirements.txt`:**
    *   Lists the Python packages required to run the project.

## Author Info

*   **Bhargavvv412:** [https://github.com/Bhargavvv412](https://github.com/Bhargavvv412)
```
