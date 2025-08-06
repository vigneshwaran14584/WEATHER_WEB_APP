from flask import Flask, render_template, request
import requests
import sqlite3
from datetime import datetime
import os  # <-- Add this import

app = Flask(__name__)
API_KEY = "e1d8a4f60e97286bc2b2fd178e27e1ca"  # Your real OpenWeatherMap API key
DB_NAME = "weather_data.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temperature REAL,
            humidity INTEGER,
            wind_speed REAL,
            condition TEXT,
            date_time TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url)
    data = res.json()
    if data.get("cod") != 200:
        print("API error:", data)
        return None
    weather = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
        "condition": data["weather"][0]["description"].title(),
        "date_time": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    return weather

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    city = ""
    if request.method == "POST":
        city = request.form.get("city")
        weather = get_weather(city)
        if weather:
            conn = sqlite3.connect(DB_NAME)
            c = conn.cursor()
            c.execute('''
                INSERT INTO weather (city, temperature, humidity, wind_speed, condition, date_time)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (weather["city"], weather["temperature"], weather["humidity"],
                  weather["wind_speed"], weather["condition"], weather["date_time"]))
            conn.commit()
            conn.close()
    return render_template("index.html", weather=weather, user_city=city)

if __name__ == "__main__":
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)  # Force delete old db
    init_db()
    app.run(debug=True)
