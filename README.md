Weather Data ETL Pipeline
An end-to-end ETL pipeline that extracts daily weather data for Hyderabad from the Open-Meteo API, cleans and transforms it with Python and Pandas, and loads it into a MySQL database.

![Pipeline diagram](PIPELINE-DIAGRAM.JPG)

Tools
Python, Pandas, Requests, SQLAlchemy, MySQL

Pipeline Flow
1. Extract  : pull 30 days of weather data from the API
2. Transform: rename columns, fix data types, remove duplicates, handle missioues, add average temperature
3. Load     : store the clean data in a MySQL table named daily_weather

How to Run
1. Create a MySQL database named weather_db
2. Install the libraries:pip install-r requirements.txt
3. Update the database password in load.py
4. Run:python main.py

   Author
   https://www.linkedin.com/in/maheshboya1711//
