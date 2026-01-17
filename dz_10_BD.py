import sqlite3
from datetime import datetime
import requests
from bs4 import BeautifulSoup


conn = sqlite3.connect("weather.db")
cur = conn.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS weather (
    date_time TEXT,
    temperature INTEGER
)
""")

url = "https://sinoptik.ua/pohoda/lviv"
headers = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")


temp_tag = soup.find("p", class_="today-temp")

if temp_tag:
    temperature = int(temp_tag.text.replace("°", "").strip())
    date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    cur.execute(
        "INSERT INTO weather (date_time, temperature) VALUES (?, ?)",
        (date_time, temperature)
    )

    print(f"Записано: {date_time}, {temperature}°C")
else:
    print("Температуру не знайдено")


conn.commit()
conn.close()