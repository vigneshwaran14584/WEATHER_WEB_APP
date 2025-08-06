# WEATHER_WEB_APP

#🌦️ Weather Forecast Web App

A sleek and simple Flask-based web application that fetches real-time weather data 🌍 using the OpenWeatherMap API and stores it in a SQLite database 💾.

<img width="1365" height="767" alt="output" src="https://github.com/user-attachments/assets/46d38dfa-974b-4af6-a571-84365c058e5a" />

#🚀 Features


🔍 Search weather by city name


🌡️ Displays temperature, humidity, wind speed, and condition


🕒 Stores weather history with date & time


💽 Uses SQLite for lightweight data persistence


📡 Real-time data from OpenWeatherMap API


#🛠️ Technologies Used
🐍 Python 3


🔥 Flask


🌐 OpenWeatherMap API


🗃️ SQLite


🖥️ HTML (via Jinja2 templates)


#📷 Sample Output

When a user searches for a city:

          City: London
          Temperature: 22.5 °C
          Humidity: 60 %
          Wind Speed: 5.4 m/s
          Condition: Clear Sky
          Time: 2025-08-06 09:45
          
#📁 Project Structure

├── app.py              # Main Flask application

├── weather_data.db     # SQLite DB storing past weather entries

├── templates/

│   └── index.html      # Main HTML page for UI


#🔑 Setup Instructions



(Make sure you’re using a virtual environment)


pip install flask requests

Set up API key

Replace the placeholder key in app.py:

            API_KEY = "your_openweathermap_api_key"
Run the application

            python app.py

Open in browser

            Navigate to: http://127.0.0.1:5000

🧠 How It Works

On startup, the app initializes a SQLite database.


Users input a city name via a simple HTML form.


The app fetches weather data using the OpenWeatherMap API.


Data is stored in the local DB and displayed on the frontend.


