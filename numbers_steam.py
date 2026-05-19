import tkinter as tk
from tkinter import *
from datetime import datetime
import time
import json
from PIL import Image, ImageTk
import steam_api
from io import BytesIO
import requests

#Create Window
root = tk.Tk()
root.geometry("500x500")
root.title("Dashboard")
root.configure(bg='#c7d5e0')

#  Time tracker
def update_time():
    global second
    second += 1
    hours = second // 3600
    minutes = second // 60
    seconds = second % 60
    time_label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")
    root.after(1000, update_time) 

#Color Pallet
#FFE3E0
#FBC3BC
#F7A399
#F38375
#EF6351

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////#

# Time and Date GUI
second = 0

top_bg = tk.Canvas(root, width=60, height=60, highlightthickness=0).place(x=0, y=0)

time_label = tk.Label(root, font=('Arial', 18), bg='#FBC3BC')
time_label.place(x=0, y=38)
update_time()

date_label = tk.Label(top_bg, text=datetime.now().strftime('%A, %d %B %Y'), font='Montserrat 20', bg='#FFE3E0', fg='black').place(
    x=0, y=0)


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////#
# Steam Game Sessions
# The refrence API for Steam https://developer.valvesoftware.com/wiki/Steam_Web_API#GetPlayerSummaries_.28v0001.29
steam_box = tk.Canvas(root, width=590, height=520, bg='#EF6351', highlightthickness=0).place(x=390, y=240)



# Open the JSON file and load its contents
def game_icon(parent, json_file_path):
    with open(json_file_path, "r") as file:
        data = json.load(file)

    games = data['Info']['response']['games']
    for game in games:
        appid = game['appid']
        img_icon_url = game['img_icon_url']
        game_name = game['name']
        time_spent_two_weeks = game['playtime_2weeks']
        url = f'https://media.steampowered.com/steamcommunity/public/images/apps/{appid}/{img_icon_url}.jpg'

        response = requests.get(url)
        if response.status_code == 200 and time_spent_two_weeks > 7:
            img = Image.open(BytesIO(response.content))
            img = img.resize((20, 20), Image.Resampling.LANCZOS)  # Resize if necessary
            photo = ImageTk.PhotoImage(img)
            index = 2
            icon_label = tk.Label(parent, image=photo)
            icon_label.image = photo  # Keep a reference!
            icon_label.pack()
            
            name_label = tk.Label(parent, text=game_name, font='Montserrat 12')
            name_label.pack()
            
            time_label = tk.Label(parent, text=time_spent_two_weeks, font='Montserrat 12')
            time_label.pack()
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////#
# Ebay Books going on sale
  
  
json_file_path = "C:\\Users\\Willi\\Desktop\\CODE\\Python\\GUI\\steam.json"
game_icon(root, json_file_path)

root.mainloop()