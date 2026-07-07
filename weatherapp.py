import tkinter as tk
from tkinter import messagebox
import requests
from datetime import datetime
from PIL import Image, ImageTk
from io import BytesIO

# ==========================
# API KEY
# ==========================

API_KEY = "YOUR_API_KEY"


# ==========================
# CHANGE THEME
# ==========================

def change_theme(weather):

    weather = weather.lower()

    bg = "#6CB4EE"
    header = "#1976D2"

    if "clear" in weather:
        bg = "#87CEEB"
        header = "#1E88E5"

    elif "cloud" in weather:
        bg = "#CFD8DC"
        header = "#607D8B"

    elif "rain" in weather:
        bg = "#90CAF9"
        header = "#1565C0"

    elif "thunder" in weather:
        bg = "#455A64"
        header = "#263238"

    elif "snow" in weather:
        bg = "#E3F2FD"
        header = "#64B5F6"

    window.configure(bg=bg)
    header_frame.configure(bg=header)
    title_label.configure(bg=header)
    datetime_label.configure(bg=header)
    search_frame.configure(bg=bg)


# ==========================
# PLACEHOLDER
# ==========================

def clear_placeholder(event):
    if city_entry.get() == "Enter city name...":
        city_entry.delete(0, tk.END)
        city_entry.config(fg="black")


def add_placeholder(event):
    if city_entry.get() == "":
        city_entry.insert(0, "Enter city name...")
        city_entry.config(fg="gray")


# ==========================
# CLOCK
# ==========================

def update_time():

    now = datetime.now()

    datetime_label.config(
        text=now.strftime("%d-%m-%Y   %I:%M:%S %p")
    )

    window.after(1000, update_time)


# ==========================
# GET WEATHER
# ==========================

def get_weather(event=None):

    city = city_entry.get().strip()

    if city == "" or city == "Enter city name...":
        messagebox.showwarning(
            "Warning",
            "Please enter a city name."
        )
        return
    
    weather_url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    forecast_url = (
        f"https://api.openweathermap.org/data/2.5/forecast?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    try:

        response = requests.get(weather_url, timeout=5)
        window.update()

        forecast_response = requests.get(
            forecast_url,
            timeout=5
        )

        if response.status_code != 200:

            messagebox.showerror(
                "Error",
                "City not found."
            )

            return

        data = response.json()

        forecast_data = forecast_response.json()

        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        temp_min = data["main"]["temp_min"]
        temp_max = data["main"]["temp_max"]

        description = data["weather"][0]["description"].title()

        sunrise = datetime.fromtimestamp(
            data["sys"]["sunrise"]
        ).strftime("%I:%M %p")

        sunset = datetime.fromtimestamp(
            data["sys"]["sunset"]
        ).strftime("%I:%M %p")

        change_theme(description)

        icon = data["weather"][0]["icon"]

        icon_url = (
            f"https://openweathermap.org/img/wn/{icon}@2x.png"
        )

        icon_response = requests.get(icon_url,timeout=5)

        image = Image.open(
            BytesIO(icon_response.content)
        )

        image = image.resize((160, 160))

        photo = ImageTk.PhotoImage(image)

        weather_icon.config(image=photo)
        weather_icon.image = photo

        temperature_label.config(
            text=f"{temperature:.1f}°C"
        )

        city_label.config(
            text=f"{city_name}, {country}"
        )

        weather_label.config(
            text=description
        )

        feels_like_label.config(
            text=f"Feels Like {feels_like:.1f}°C"
        )

        humidity_value.config(
            text=f"{humidity}%"
        )

        wind_value.config(
            text=f"{wind} m/s"
        )

        max_temp_value.config(
            text=f"{temp_max:.1f}°C"
        )

        min_temp_value.config(
            text=f"{temp_min:.1f}°C"
        )

        sunrise_value.config(
            text=sunrise
        )

        sunset_value.config(
            text=sunset
        )

        for widget in forecast_cards.winfo_children():
            widget.destroy()

        forecast = forecast_data["list"]

        for i in [0, 8, 16, 24, 32]:

            item = forecast[i]

            day = datetime.fromtimestamp(
                item["dt"]
            ).strftime("%a")

            temp = item["main"]["temp"]

            weather = item["weather"][0]["main"]

            icon = item["weather"][0]["icon"]

            icon_url = (
                f"https://openweathermap.org/img/wn/{icon}.png"
            )

            icon_response = requests.get(icon_url)

            img = Image.open(
                BytesIO(icon_response.content)
            )

            img = img.resize((1,1))

            photo = ImageTk.PhotoImage(img)

            card_colors = [
                            "#E3F2FD",   # Monday - Light Blue
                            "#E8F5E9",   # Tuesday - Light Green
                            "#FFF8E1",   # Wednesday - Light Yellow
                            "#F3E5F5",   # Thursday - Light Purple
                            "#FCE4EC"    # Friday - Light Pink
                        ]

            card = tk.Frame(
                        forecast_cards,
                        bg=card_colors[i//8],
                        bd=1,
                        relief="solid",
                        padx=5,
                        pady=5,
                        width=180,
                        height=240
                    )

            card.pack_propagate(False)

            card.grid_propagate(False)
            card.grid(
                        row=0,
                        column=i//8,
                        padx=10,
                        pady=10,
                        sticky="n"

                    )

            tk.Label(
                card,
                text=day,
                font=("Segoe UI",16,"bold"),
                bg=card_colors[i//8]
            ).pack()

            icon_lbl = tk.Label(
                card,
                image=photo,
                bg=card_colors[i//8]
            )

            icon_lbl.image = photo

            icon_lbl.pack()

            tk.Label(
                card,
                text=f"{temp:.1f}°C",
                font=("Segoe UI",18,"bold"),
                bg=card_colors[i//8]
            ).pack()

            tk.Label(
                card,
                text=weather,
                font=("Segoe UI",12),
                bg=card_colors[i//8]
            ).pack()

    except Exception:
        search_button.config(state="normal", text="🔍 Search")
        messagebox.showerror(
            "Error",
            "Please check your internet connection."
        )

# ==========================
# MAIN WINDOW
# ==========================

window = tk.Tk()

window.title("Weather Forecast App")

window.geometry("900x850")

window.minsize(1000, 950)

window.configure(bg="#6CB4EE")

window.state("zoomed")


# ==========================
# HEADER
# ==========================

header_frame = tk.Frame(
    window,
    bg="#2F80ED",
    height=120
)

header_frame.pack(fill="x")

title_label = tk.Label(
    header_frame,
    text="🌤 Weather Forecast",
    font=("Segoe UI", 32, "bold"),
    bg="#2F80ED",
    fg="white"
)

title_label.pack(pady=(12,0))

datetime_label = tk.Label(
    header_frame,
    text="",
    font=("Segoe UI",15),
    bg="#2F80ED",
    fg="white"
)


datetime_label.pack()


# ==========================
# SEARCH FRAME
# ==========================

search_frame = tk.Frame(
    window,
    bg="#6CB4EE"
)

search_frame.pack(pady=20)

city_entry = tk.Entry(
    search_frame,
    font=("Segoe UI",18),
    width=32,
    relief="flat",
    bd=5
)

city_entry.pack(
    side="left",
    padx=10
)

city_entry.insert(
    0,
    "Enter city name..."
)

city_entry.config(
    fg="gray"
)

city_entry.bind(
    "<FocusIn>",
    clear_placeholder
)

city_entry.bind(
    "<FocusOut>",
    add_placeholder
)

city_entry.bind(
    "<Return>",
    get_weather
)

search_button = tk.Button(
    search_frame,
    text="🔍 Search",
    command=get_weather,
    bg="#1565C0",
    fg="white",
    font=("Segoe UI",16,"bold"),
    padx=25,
    pady=5,
    relief="flat"
)

search_button.pack(
    side="left"
)


# ==========================
# MAIN CARD
# ==========================

main_card = tk.Frame(
    window,
    bg="white",
    bd=2,
    relief="ridge"
)

main_card.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True,
    
)


# ==========================
# WEATHER SECTION
# ==========================

weather_frame = tk.Frame(
    main_card,
    bg="white"
)

weather_frame.pack(pady=2)

left_frame = tk.Frame(
    weather_frame,
    bg="white"
)

left_frame.pack(
    side="left",
    padx=40
)

right_frame = tk.Frame(
    weather_frame,
    bg="white"
)

right_frame.pack(
    side="left",
    padx=40
)
weather_icon = tk.Label(
    left_frame,
    bg="white"
)
weather_icon.pack()

# Default Weather Icon
icon_url = "https://openweathermap.org/img/wn/02d@4x.png"

response = requests.get(icon_url)

img = Image.open(BytesIO(response.content))

img = img.resize((180,180))

default_photo = ImageTk.PhotoImage(img)

weather_icon.config(image=default_photo)

weather_icon.image = default_photo


weather_icon.pack()

temperature_label = tk.Label(
    right_frame,
    text="🌤 Weather Forecast",
    font=("Segoe UI",40,"bold"),
    bg="white",
    fg="#1E2A5A"
)

temperature_label.pack(
    anchor="w"
)

city_label = tk.Label(
    right_frame,
    text="Search any city",
    font=("Segoe UI",28,"bold"),
    bg="white"
)

city_label.pack(
    anchor="w"
)

weather_label = tk.Label(
    right_frame,
    text="to get live weather updates",
    font=("Segoe UI",20),
    bg="white",
    fg="#5E6AD2"
)

weather_label.pack(
    anchor="w"
)

feels_like_label = tk.Label(
    right_frame,
    text="",
    font=("Segoe UI",18),
    bg="white"
)

feels_like_label.pack(
    anchor="w",
    pady=5
) 


# ==========================
# INFO FRAME
# ==========================

info_frame = tk.Frame(
    main_card,
    bg="white"
)

info_frame.pack(pady=2)


# ==========================
# ROW 1
# ==========================
humidity_frame = tk.Frame(
    info_frame,
    bg="#E3F2FD",
    padx=12,
    pady=12,
    bd=0,
    relief="solid"
)

humidity_frame.grid(row=0, column=0, padx=10, pady=10)

tk.Label(
    humidity_frame,
    text="💧 Humidity",
    font=("Segoe UI",11,"bold"),
    bg="white"
).pack()

humidity_value = tk.Label(
    humidity_frame,
    text="--%",
    font=("Segoe UI",20,"bold"),
    bg="white"
)

humidity_value.pack()


wind_frame = tk.Frame(
    info_frame,
    bg="#E8F5E9",
    padx=20,
    pady=20,
    bd=0
)


wind_frame.grid(row=0, column=1, padx=10, pady=10)

tk.Label(
    wind_frame,
    text="💨 Wind",
    font=("Segoe UI",11,"bold"),
    bg="white"
).pack()

wind_value = tk.Label(
    wind_frame,
    text="-- m/s",
    font=("Segoe UI",20,"bold"),
    bg="white"
)

wind_value.pack()


max_temp_frame = tk.Frame(
    info_frame,
    bg="#FFF3E0",
    padx=20,
    pady=20,
    bd=0
)

max_temp_frame.grid(row=0, column=2, padx=10, pady=10)

tk.Label(
    max_temp_frame,
    text="🔺 Max Temp",
    font=("Segoe UI",11,"bold"),
    bg="white"
).pack()

max_temp_value = tk.Label(
    max_temp_frame,
    text="--°C",
    font=("Segoe UI",20,"bold"),
    bg="white"
)

max_temp_value.pack()


# ==========================
# ROW 2
# ==========================

min_temp_frame = tk.Frame(
    info_frame,
    bg="#E1F5FE",
    padx=20,
    pady=20,
    bd=0
)

min_temp_frame.grid(row=0, column=3, padx=10, pady=10)

tk.Label(
    min_temp_frame,
    text="🔻 Min Temp",
    font=("Segoe UI",11,"bold"),
    bg="white"
).pack()

min_temp_value = tk.Label(
    min_temp_frame,
    text="--°C",
    font=("Segoe UI",20,"bold"),
    bg="white"
)

min_temp_value.pack()


sunrise_frame = tk.Frame(
    info_frame,
    bg="#FFFDE7",
    padx=20,
    pady=20,
    bd=0
)

sunrise_frame.grid(row=0, column=4, padx=10, pady=10)

tk.Label(
    sunrise_frame,
    text="🌅 Sunrise",
    font=("Segoe UI",11,"bold"),
    bg="white"
).pack()

sunrise_value = tk.Label(
    sunrise_frame,
    text="--:--",
    font=("Segoe UI",18,"bold"),
    bg="white"
)

sunrise_value.pack()


sunset_frame = tk.Frame(
    info_frame,
    bg="#F3E5F5",
    padx=20,
    pady=20,
    bd=0
)

sunset_frame.grid(row=0, column=5, padx=10, pady=10)

tk.Label(
    sunset_frame,
    text="🌇 Sunset",
    font=("Segoe UI",11,"bold"),
    bg="white"
).pack()

sunset_value = tk.Label(
    sunset_frame,
    text="--:--",
    font=("Segoe UI",18,"bold"),
    bg="white"
)

sunset_value.pack()

# ==========================
# 5-DAY FORECAST SECTION
# ==========================

forecast_frame = tk.Frame(
    main_card,
    bg="white"
)

forecast_frame.pack(
    fill="x",
    pady=2
)

forecast_title = tk.Label(
    forecast_frame,
    text="5-Day Forecast",
    font=("Segoe UI",18,"bold"),
    bg="white"
)

forecast_title.pack(pady=(5,2))

forecast_cards = tk.Frame(
    forecast_frame,
    bg="white"
)

forecast_cards.pack(pady=10)
for i in range(5):
    forecast_cards.grid_columnconfigure(i, weight=1)

forecast_cards.update_idletasks()
forecast_frame.update_idletasks()
main_card.update_idletasks()
window.update_idletasks()


# ==========================
# FOOTER
# ==========================

footer = tk.Frame(
    window,
    bg="#1976D2",
    height=40
)

footer.pack(
    fill="x",
    side="bottom"
)

footer_label = tk.Label(
    footer,
    text="Powered by OpenWeather API | Developed with Python & Tkinter",
    font=("Segoe UI",10),
    bg="#1976D2",
    fg="white"
)

footer_label.pack(
    pady=10
)


# ==========================
# START APPLICATION
# ==========================

update_time()

window.mainloop()
