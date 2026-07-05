import sqlite3
import os
from datetime import datetime

DATABASE_FOLDER = "database"
DATABASE_NAME = "weather.db"
DATABASE_PATH = os.path.join(DATABASE_FOLDER, DATABASE_NAME)


class Database:

    def __init__(self):

        os.makedirs(DATABASE_FOLDER, exist_ok=True)

        self.connection = sqlite3.connect(DATABASE_PATH)

        self.connection.execute("PRAGMA foreign_keys = ON")

        self.cursor = self.connection.cursor()

        self.create_tables()

    # ==========================================================
    # Create Tables
    # ==========================================================

    def create_tables(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS Cities(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            city_name TEXT NOT NULL,

            country TEXT,

            latitude REAL,

            longitude REAL,

            UNIQUE(city_name,country)

        )

        """)

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS SearchHistory(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            city_id INTEGER NOT NULL,

            search_date TEXT NOT NULL,

            FOREIGN KEY(city_id)
            REFERENCES Cities(id)

        )

        """)

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS Favorites(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            city_id INTEGER UNIQUE,

            FOREIGN KEY(city_id)
            REFERENCES Cities(id)

        )

        """)

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS WeatherCache(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            city_id INTEGER UNIQUE,

            temperature REAL,

            humidity INTEGER,

            pressure INTEGER,

            wind_speed REAL,

            description TEXT,

            icon TEXT,

            weather_datetime TEXT,

            FOREIGN KEY(city_id)
            REFERENCES Cities(id)

        )

        """)

        self.connection.commit()

    # ==========================================================
    # Cities
    # ==========================================================

    def get_city(self, city_name):

        self.cursor.execute(

            "SELECT * FROM Cities WHERE LOWER(city_name)=LOWER(?)",

            (city_name,)

        )

        return self.cursor.fetchone()


    def add_city(

        self,

        city_name,

        country,

        latitude,

        longitude

    ):

        city = self.get_city(city_name)

        if city:

            return city[0]

        self.cursor.execute("""

        INSERT INTO Cities

        (city_name,country,latitude,longitude)

        VALUES(?,?,?,?)

        """,

        (

            city_name,

            country,

            latitude,

            longitude

        ))

        self.connection.commit()

        return self.cursor.lastrowid


    # ==========================================================
    # Search History
    # ==========================================================

    def save_search_history(

        self,

        city_id

    ):

        now = datetime.now().strftime(

            "%Y-%m-%d %H:%M:%S"

        )

        self.cursor.execute("""

        INSERT INTO SearchHistory

        (city_id,search_date)

        VALUES(?,?)

        """,

        (

            city_id,

            now

        ))

        self.connection.commit()


    def get_history(self):

        self.cursor.execute("""

        SELECT

        Cities.city_name,

        SearchHistory.search_date

        FROM SearchHistory

        JOIN Cities

        ON SearchHistory.city_id = Cities.id

        ORDER BY SearchHistory.id DESC

        """)

        return self.cursor.fetchall()
        # ==========================================================
    # Weather Cache
    # ==========================================================

    def save_weather_cache(

        self,
        city_id,
        temperature,
        humidity,
        pressure,
        wind_speed,
        description,
        icon

    ):

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.cursor.execute("""

        SELECT id

        FROM WeatherCache

        WHERE city_id=?

        """,

        (city_id,))

        row = self.cursor.fetchone()

        if row:

            self.cursor.execute("""

            UPDATE WeatherCache

            SET

            temperature=?,
            humidity=?,
            pressure=?,
            wind_speed=?,
            description=?,
            icon=?,
            weather_datetime=?

            WHERE city_id=?

            """,

            (

                temperature,
                humidity,
                pressure,
                wind_speed,
                description,
                icon,
                now,
                city_id

            ))

        else:

            self.cursor.execute("""

            INSERT INTO WeatherCache(

                city_id,
                temperature,
                humidity,
                pressure,
                wind_speed,
                description,
                icon,
                weather_datetime

            )

            VALUES(?,?,?,?,?,?,?,?)

            """,

            (

                city_id,
                temperature,
                humidity,
                pressure,
                wind_speed,
                description,
                icon,
                now

            ))

        self.connection.commit()


    def get_cached_weather(self, city_id):

        self.cursor.execute("""

        SELECT

        temperature,
        humidity,
        pressure,
        wind_speed,
        description,
        icon,
        weather_datetime

        FROM WeatherCache

        WHERE city_id=?

        """,

        (city_id,))

        return self.cursor.fetchone()


    # ==========================================================
    # Favorites
    # ==========================================================

    def add_favorite(self, city_id):

        self.cursor.execute("""

        INSERT OR IGNORE

        INTO Favorites(city_id)

        VALUES(?)

        """,

        (city_id,))

        self.connection.commit()


    def remove_favorite(self, city_id):

        self.cursor.execute("""

        DELETE FROM Favorites

        WHERE city_id=?

        """,

        (city_id,))

        self.connection.commit()


    def is_favorite(self, city_id):

        self.cursor.execute("""

        SELECT id

        FROM Favorites

        WHERE city_id=?

        """,

        (city_id,))

        return self.cursor.fetchone() is not None


    def get_favorites(self):

        self.cursor.execute("""

        SELECT

        Cities.id,
        Cities.city_name,
        Cities.country

        FROM Favorites

        JOIN Cities

        ON Favorites.city_id = Cities.id

        ORDER BY Cities.city_name

        """)

        return self.cursor.fetchall()


    # ==========================================================
    # Close
    # ==========================================================

    def close(self):

        self.connection.close()


# ==========================================================
# Test
# ==========================================================

if __name__ == "__main__":

    db = Database()

    print("Database Ready.")

    db.close()