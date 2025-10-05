#Tkinter Weather App with weather icons.
#We’ll fetch live data from OpenWeatherMap API and also display icons (downloaded from their servers).
#For this, we need:
#requests → to call the API
#pillow (PIL) → to display PNG weather icons in Tkinter

'''
User enters city → clicks button.
API fetches weather data + icon.
Tkinter updates label text + icon image.
Errors handled with popup messages.
'''


import os
import requests                    # send HTTP requests to OpenWeatherMap (for JSON and icon image)
import tkinter as tk               # Tkinter GUI toolkit
from tkinter import messagebox     # convenient dialog boxes (warnings/errors)
from PIL import Image, ImageTk     # Pillow: open/resize images and convert to Tkinter-compatible format
import io                          # handle bytes -> file-like object for images ,converts downloaded image bytes into a file-like object so PIL can read it.

     
# Function to fetch weather
def get_weather():

    city = city_entry.get()      #Gets the text (city name) from the Entry box.

    if not city:
        messagebox.showwarning("Input Error:","Please enter a city name")   #If empty → shows warning and stops.
        return
    
    api_key = "6bb8e623529efff3f9e298b53f6ab159"    # <-- OpenWeatherMap API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"    #q={city} → search by city,  units=metric → temperature in Celsius.


    try:
        response = requests.get(url)   #Send HTTP request to OpenWeatherMap.
        data = response.json()         #Converts response JSON into a Python dictionary.
        #print(data)
        
        if str(data.get("cod")) != "200":       #OpenWeatherMap returns a "cod" field: "200" means success,If not 200 → show error message.
            messagebox.showerror("Error",data.get("message","somthing went wrong"))
            return

     # Extract details
        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        icon_code = data["weather"][0]["icon"]
        
        # Emoji mapping for weather conditions
        emoji_map = {
    "clear sky": "☀️",
    "few clouds": "🌤",
    "broken clouds":"🌥",
    "scattered clouds":"☁️",
    "clouds":"☁️",
    "overcast": "🌥",
    "rain": "🌧",
    "shower rain":"🌧",
    "drizzle": "🌦",
    "thunderstorm": "⛈",
    "snow": "❄️",
    "mist": "🌫",
    "fog": "🌫",
    "haze": "🌫",
    "tornado": "🌪",
    "hot": "🔥",
    "cold": "🥶",
    "night": "🌙"
             }
        
        # Get emoji
        emoji = "🌍"
        for key in emoji_map:
            if key in weather.lower():
                emoji = emoji_map[key]
                break

        #Looks up the key (the first word from description) inside the emoji_map dictionary.
        #If the key exists → returns the emoji.
        #If the key is not found → returns default emoji

      # Update label text
        result_label.config(text=f"📍{city_name},{country}\n🌡️{temp}℃\n{emoji}{weather.capitalize()}")    #Updates the label to show city, country, temperature, and description.

     # will hold weather icon
     # Build the icon URL(PNG) and Downloads image bytes.
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"    #That link returns a PNG image (like 🌧 rain cloud).
        icon_response = requests.get(icon_url)   #We then download it with requests, and show it in Tkinter using PIL.
        icon_data = icon_response.content  #image bytes

     # Convert image to Tkinter format 
     # Convert bytes to an image object, resize for display, then convert to a Tkinter image
        img = Image.open(io.BytesIO(icon_data))  #io --> Convert image bytes into a PIL Image.
        img = img.resize((100,100))            #shrink or enlarge icon to 100x100 px
        tk_img = ImageTk.PhotoImage(img)      # converts PIL image to Tkinter-compatible image

        icon_label.config(image=tk_img)
        icon_label.image = tk_img


    except Exception as e:
        messagebox.showerror("Error",str(e))       #Error Handling

        

#----------------GUI------------
#Create main window (root).
root = tk.Tk()
root.title("Weather App")
root.geometry("400x400")
root.resizable(False,False)


# Load background image
try:
    
    #print("File exists?", os.path.exists("download.jpeg"))

    # Open and resize the background
    bg_img = Image.open("weather_project/download.jpeg")
    bg_img.resize((400,400))
    bg_photo = ImageTk.PhotoImage(bg_img)
    
    # Put image inside a Label 
    bg_label = tk.Label(root,image=bg_photo)
    bg_label.image = bg_photo  #keep reference

    # Place it at (0,0), stretch to window size
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)   #the label becomes a full-screen background image.

    # Send background to back layer
    bg_label.lower()   #This ensures the background stays behind other widgets.

except:
    root.config(bg="#87CEEB")   # Sky blue 


title_label =tk.Label(root,text="City Name",font = ("Arial",15,"bold"))
title_label.pack(pady=5)


city_entry =tk.Entry(root,font=("Arial",14),justify="center")
city_entry.pack(pady=10)

# Search button
search_btn = tk.Button(root, text="Click", font=("Arial", 12, "bold"),
                       bg="blue", fg="white", relief="flat",
                       command=get_weather)
search_btn.pack(pady=10)

# Weather icon
icon_label = tk.Label(root, bg="#87CEEB", bd=0)
icon_label.pack(pady=10)

# Weather info label
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"),
                         fg="#191970", justify="center")
result_label.pack(pady=10)

root.mainloop()

