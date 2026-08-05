# 🌦️ Weather App

A desktop weather application built with Python and Tkinter.

The application retrieves live weather information from the wttr.in service, stores search history in SQLite, and allows users to manage favorite cities.

---

## Features

- Live weather information
- Desktop GUI using Tkinter
- SQLite Database
- Search History
- Favorite Cities
- Weather Cache
- Three-layer Architecture
- Object-Oriented Programming
- Error Handling

---

## Technologies

- Python
- Tkinter
- SQLite
- Requests
- wttr.in API

---

## Project Structure

```
WeatherApp/
│
├── main.py
├── weather_service.py
├── database.py
├── config.py
│
├── database/
├── images/
├── icons/
└── README.md
```

---

## Screenshots

### Main Window

![Main Window](images/weather_app.png)

---

## Database

The application uses SQLite and consists of four tables:

- Cities
- SearchHistory
- Favorites
- WeatherCache

---

## Architecture

The project follows a Three-Layer Architecture:

- Presentation Layer
- Business Logic Layer
- Data Access Layer

---

## Future Improvements

- 7-Day Forecast
- Interactive Maps
- User Authentication
- Notifications
- Mobile Version
- Web Version

---

## License

MIT License
