"""
 Challenge: Real-Time Weather Logger (API + CSV)

Build a Python CLI tool that fetches real-time weather data for a given city and logs it to a CSV file for daily tracking.

Your program should:
1. Ask the user for a city name.
2. Fetch weather data using the OpenWeatherMap API.
3. Store the following in a CSV file (`weather_log.csv`):
   - Date (auto-filled as today's date)
   - City
   - Temperature (in °C)
   - Weather condition (e.g., Clear, Rain)
4. Prevent duplicate entries for the same city on the same day.
5. Allow users to:
   - Add new weather log
   - View all logs
   - Show average, highest, lowest temperatures, and most frequent condition

Bonus:
- Format the output like a table
- Handle API failures and invalid city names gracefully
"""


import os
import requests
import csv
from datetime import datetime

FILENAME= "weather.csv"
API_key = "XXXXX" #should be saved in .env
city = "patna"
def log_weather_data():
    city = input("Enter the city name: ").strip().lower()
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILENAME, 'r' ,encoding= 'utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Date"] == date and row["City"].lower() == city:
                print(f"Data already exist for {city} on {date}")
                return 
            
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}"
    
    try:
        response = requests.get(url)
        if response.status_code != 200:
            print(f"Error in API request-Error code - {response.status_code} ")
            return
        
        data = response.json()
        temp = data["main"]["temp"]
        weather = data["weather"][0]["main"]

        with open(FILENAME,'a', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([date,city,temp,weather])
            print("write successful")
        print(f"Logged: {temp} {weather} in {city.title()} on {date}")

    except Exception as e:
        print(e)


def view_logs():
    with open(FILENAME, 'r', encoding='utf-8') as f :
        reader = csv.reader(f)
        datas = list(reader)

        if len(datas) <= 1:
            print("No data in file to print ! ")
            return
        
        print("----Weather Data logs----")
        print("-" * 50)
        for row in datas[1:]:
            print(f"{row[0]} , {row[1]} , {row[2]} , {row[3]}")
        print("-" * 50)


def main():
    while True:
        print("\nReal time weather logger")
        print("1. Add weather log")
        print("2. View weather log")

        choice = input("Choose an option: ").strip()

        if  choice == '1':
            log_weather_data()
        elif choice == "2": 
            view_logs()
        else:
            break
        
    


if not os.path.exists(FILENAME):
    with open(FILENAME, 'w' , encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date","City","Temperature","Weather"])


if __name__ == '__main__':
    main()

