from datetime import datetime
import tkinter as tk
from tkinter import messagebox
from tkinter import Toplevel, Listbox, END

from weather_service import WeatherService
from database import Database

service = WeatherService()
db = Database()

current_city_id = None


# =====================================================
# دریافت اطلاعات هوا
# =====================================================

def get_weather():

    global current_city_id

    city = textfield.get().strip()

    if city == "":
        messagebox.showerror("Weather", "Please enter a city.")
        return

    data = service.get_current_weather(city)

    # ------------------------------
    # اگر اینترنت نبود
    # ------------------------------

    if data is None:

        city_db = db.get_city(city)

        if city_db:

            cache = db.get_cached_weather(city_db[0])

            if cache:

                city_label.config(text=city_db[1])

                clock.config(
                    text=datetime.now().strftime("%I:%M %p")
                )

                time_label.config(
                    text="OFFLINE MODE"
                )

                temp_label.config(
                    text=f"{cache[0]}°C"
                )

                humidity_label.config(
                    text=cache[1]
                )

                pressure_label.config(
                    text=cache[2]
                )

                wind_label.config(
                    text=cache[3]
                )

                description_label.config(
                    text=cache[4]
                )

                condition_label.config(
                    text="Cached Weather"
                )

                return

        messagebox.showerror(
            "Weather",
            "No Internet / No Cached Data."
        )

        return

    # ------------------------------
    # ذخیره شهر
    # ------------------------------

    current_city_id = db.add_city(

        data["city"],

        data["country"],

        data["latitude"],

        data["longitude"]

    )

    # ------------------------------
    # ثبت تاریخچه
    # ------------------------------

    db.save_search_history(
        current_city_id
    )

    # ------------------------------
    # ثبت کش
    # ------------------------------

    db.save_weather_cache(

        current_city_id,

        data["temperature"],

        data["humidity"],

        data["pressure"],

        data["wind_speed"],

        data["description"],

        data["icon"]

    )

    # ------------------------------
    # نمایش اطلاعات
    # ------------------------------

    city_label.config(
        text=data["city"]
    )

    clock.config(

        text=datetime.now().strftime(
            "%I:%M %p"
        )

    )

    time_label.config(
        text="LOCAL TIME"
    )

    temp_label.config(
        text=f"{data['temperature']}°C"
    )

    condition_label.config(
        text=data["description"]
    )

    wind_label.config(
        text=data["wind_speed"]
    )

    humidity_label.config(
        text=data["humidity"]
    )

    pressure_label.config(
        text=data["pressure"]
    )

    description_label.config(
        text=data["description"]
    )

    update_favorite_button()


# =====================================================
# Favorite
# =====================================================

def toggle_favorite():

    global current_city_id

    if current_city_id is None:

        return

    if db.is_favorite(current_city_id):

        db.remove_favorite(current_city_id)

    else:

        db.add_favorite(current_city_id)

    update_favorite_button()


def update_favorite_button():

    if current_city_id is None:

        favorite_button.config(text="☆")

        return

    if db.is_favorite(current_city_id):

        favorite_button.config(text="★")

    else:

        favorite_button.config(text="☆")
        # =====================================================
# History Window
# =====================================================

def show_history():

    window = Toplevel(root)

    window.title("Search History")

    window.geometry("400x350")

    history_list = Listbox(

        window,

        font=("Arial", 14),

        width=40,

        height=15

    )

    history_list.pack(pady=20)

    rows = db.get_history()

    if len(rows) == 0:

        history_list.insert(END, "No Search History")

        return

    for city, date in rows:

        history_list.insert(

            END,

            f"{city}    ({date})"

        )


# =====================================================
# Main Window
# =====================================================

root = tk.Tk()

root.title("Weather Management System")

root.geometry("900x500+300+200")

root.resizable(False, False)


# =====================================================
# Images
# =====================================================

search_image = tk.PhotoImage(
    file="images/search.png"
)

search_icon = tk.PhotoImage(
    file="images/search_icon.png"
)

logo_image = tk.PhotoImage(
    file="images/logo.png"
)

frame_image = tk.PhotoImage(
    file="images/box.png"
)


# =====================================================
# Search Area
# =====================================================

search_image_label = tk.Label(

    root,

    image=search_image

)

search_image_label.pack(

    pady=20,

    side=tk.TOP

)


textfield = tk.Entry(

    root,

    justify="center",

    width=17,

    font=("Poppins",25,"bold"),

    bg="#404040",

    fg="white",

    border=0

)

textfield.place(

    x=280,

    y=40

)


search_button = tk.Button(

    root,

    image=search_icon,

    border=0,

    bg="#404040",

    cursor="hand2",

    command=get_weather

)

search_button.place(

    x=590,

    y=34

)


# =====================================================
# Favorite Button
# =====================================================

favorite_button = tk.Button(

    root,

    text="☆",

    font=("Arial",24),

    fg="gold",

    bg="white",

    relief="flat",

    cursor="hand2",

    command=toggle_favorite

)

favorite_button.place(

    x=760,

    y=35

)


# =====================================================
# History Button
# =====================================================

history_button = tk.Button(

    root,

    text="History",

    font=("Arial",12,"bold"),

    bg="#1ab5ef",

    fg="white",

    cursor="hand2",

    command=show_history

)

history_button.place(

    x=760,

    y=90
)


# =====================================================
# Logo
# =====================================================

logo_label = tk.Label(

    root,

    image=logo_image

)

logo_label.pack(

    side=tk.TOP

)


# =====================================================
# Bottom Frame
# =====================================================

frame_label = tk.Label(

    root,

    image=frame_image

)

frame_label.pack(

    side=tk.BOTTOM,

    pady=10

)


# =====================================================
# City
# =====================================================

city_label = tk.Label(

    root,

    font=("Arial",40,"bold"),

    fg="#e355cd"

)

city_label.place(

    x=120,

    y=160

)


# =====================================================
# Time
# =====================================================

time_label = tk.Label(

    root,

    font=("Arial",20,"bold"),

    fg="#4b4bcc"

)

time_label.place(

    x=120,

    y=230

)


clock = tk.Label(

    root,

    font=("Helvetica",20),

    fg="#4b4bcc"

)

clock.place(

    x=120,

    y=270

)
# =====================================================
# Labels
# =====================================================

label1 = tk.Label(
    root,
    text="WIND",
    font=("Helvetica",15,"bold"),
    fg="white",
    bg="#1ab5ef"
)
label1.place(x=120,y=400)

label2 = tk.Label(
    root,
    text="HUMIDITY",
    font=("Helvetica",15,"bold"),
    fg="white",
    bg="#1ab5ef"
)
label2.place(x=280,y=400)

label3 = tk.Label(
    root,
    text="DESCRIPTION",
    font=("Helvetica",15,"bold"),
    fg="white",
    bg="#1ab5ef"
)
label3.place(x=450,y=400)

label4 = tk.Label(
    root,
    text="PRESSURE",
    font=("Helvetica",15,"bold"),
    fg="white",
    bg="#1ab5ef"
)
label4.place(x=670,y=400)


# =====================================================
# Weather Labels
# =====================================================

temp_label = tk.Label(
    root,
    font=("Arial",70,"bold"),
    fg="#e355cd"
)
temp_label.place(x=590,y=170)


condition_label = tk.Label(
    root,
    font=("Arial",15,"bold"),
    fg="#4b4bcc"
)
condition_label.place(x=590,y=270)


wind_label = tk.Label(
    root,
    text="...",
    font=("Arial",20,"bold"),
    bg="#1ab5ef",
    fg="#404040"
)
wind_label.place(x=120,y=430)


humidity_label = tk.Label(
    root,
    text="...",
    font=("Arial",20,"bold"),
    bg="#1ab5ef",
    fg="#404040"
)
humidity_label.place(x=280,y=430)


description_label = tk.Label(
    root,
    text="...",
    font=("Arial",18,"bold"),
    bg="#1ab5ef",
    fg="#404040"
)
description_label.place(x=450,y=430)


pressure_label = tk.Label(
    root,
    text="...",
    font=("Arial",20,"bold"),
    bg="#1ab5ef",
    fg="#404040"
)
pressure_label.place(x=670,y=430)


# =====================================================
# Enter Key
# =====================================================

textfield.bind(
    "<Return>",
    lambda event: get_weather()
)


# =====================================================
# Window Close
# =====================================================

def on_closing():

    db.close()

    root.destroy()


root.protocol(
    "WM_DELETE_WINDOW",
    on_closing
)


# =====================================================
# Start
# =====================================================

update_favorite_button()

root.mainloop()