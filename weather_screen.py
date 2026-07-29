import requests
from tkinter import messagebox
import tkinter as tk
# give me api keys
API_KEY="8017ff7facd2f460b3a099672876b78d"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather():
    city=city_entry.get().strip()
    zip_cd=zip_entry.get().strip()
    #agar parameter right so age ki process hogi
    if city:
        params={"q":city,"appid":API_KEY,"units":"metric"}
    elif zip_cd:
        params={"zip":f"{zip_cd},IN","appid":API_KEY,"units":"metric"}
    else:
        messagebox.showerror("Input missing","please Enter a city name or zip code")
        return
    try:
        response = requests.get(BASE_URL, params=params)

        print(response.status_code)
        print(response.text)
        if response.status_code==200:
            data=response.json()
            city=data["name"]
            temp=data["main"]["temp"]
            humidity=data["main"]["humidity"]
            desc=data["weather"][0]["description"].title()

            result_label.config(
                text=f"📍 Location: {city}\n\n"
                     f"🌡️ Temperature: {temp}°C\n\n"
                     f"💧 Humidity: {humidity}%\n\n"
                     f"☁️ Condition: {desc}",
                fg="#1c1c1c"
            )
        elif response.status_code==404:
            messagebox.showerror("Not Found","City or Zip code not found.Please verify spelling and try again")
        elif response.status_code==401:
            messagebox.showerror("Unauthorized","Invalid API key.Please check your API key and try again")
        else:
            messagebox.showerror("Error",f"Server Returnrd error code:{response.status_code}")
    except requests.exceptions.RequestException:
        messagebox.showerror("Connection Error","Please check your internet connection and try again")

root=tk.Tk()
root.title("Weather App")
root.geometry("400x400")

tk.Label(root,text="Enter a city name:").pack(pady=5)
city_entry=tk.Entry(root)
city_entry.pack(pady=5)

tk.Label(root,text="enter a zip code:").pack(pady=5)
zip_entry=tk.Entry(root)
zip_entry.pack(pady=5)

submit_btn=tk.Button(
          root,
          text="Get Weather Info",
          command=fetch_weather,
          font=("Arial",11,"bold"),
          bg="#007bff",
          fg="white",
          activebackground="#0056b3",
          activeforeground="white",
          cursor="hand2" 
)
submit_btn.pack(pady=25)

# Visual Display Card for Results
result_frame = tk.Frame(root, bg="#ffffff", bd=1, relief="solid")
result_frame.pack(fill="both", expand=True, padx=40, pady=(0, 30))

result_label = tk.Label(
    result_frame, 
    text="Enter a location above\nto retrieve active data.", 
    font=("Arial", 11), 
    bg="#ffffff", 
    fg="#777777",
    justify="left"
)
result_label.pack(expand=True, padx=20, pady=20)


root.mainloop()
