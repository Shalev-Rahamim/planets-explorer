# 🪐 NASA Planets Explorer

A dynamic web application built with **FastAPI**, **Pandas**, and **Matplotlib** that allows users to explore, analyze, and visualize NASA's exoplanet dataset.

This project was developed as a final assignment, demonstrating server-side rendering with Jinja2, data analysis, and Object-Oriented Programming (OOP) principles.

## 🚀 Features

### 1. 📊 Visual Analysis (Questions)
Interactive page with 5 predefined analytical questions. Each question generates a real-time **Matplotlib** plot and a summary table:
* **Discoveries per Year:** Line chart showing the top 10 years of discovery.
* **Counts by Method:** Bar chart of the most common discovery methods.
* **Orbital Period Distribution:** Log-scale histogram of orbital periods.
* **Mass Distribution:** Log-scale histogram of planetary masses.
* **Method vs. Average Mass:** Analysis of planet mass relative to the discovery method.

### 2. 🔍 Data Explorer
A powerful interface to view the raw data with advanced filtering capabilities:
* **Column Selection:** Choose specific columns to display.
* **Smart Filtering:** Filter by Year, Method, Mass, etc. using operators (`>`, `<`, `=`, `contains`).
* **Limit Results:** Control the number of rows displayed.
* **CSV Export:** (Bonus) Download the filtered dataset as a CSV file.

### 3. ✨ Bonus Features
* **Intergalactic Travel Agent:** A fun feature that recommends a "vacation" to a random planet with humorous reviews based on distance and discovery year.
* **Custom 404/Error Handling:** User-friendly error messages.

## 🛠️ Tech Stack

* **Backend:** Python 3.x, FastAPI
* **Data Analysis:** Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn
* **Frontend:** HTML5, Jinja2 Templates, Bootstrap 5, CSS3
* **Server:** Uvicorn

## 📂 Project Structure

```text
Planets_Project/
├── main.py                   # Application entry point
├── dependencies.py           # Dependency injection setup
├── requirements.txt          # Python dependencies
├── .gitignore                # Git ignore rules
│
├── routers/                  # API Routes
│   ├── pages.py              # HTML Page routes (Home, Questions, Travel)
│   └── data.py               # Data processing routes (Filter, Export)
│
├── services/                 # Business Logic (OOP)
│   ├── data_service.py       # Loads and filters the DataFrame
│   └── analysis_service.py   # Generates plots and answers questions
│
├── templates/                # Jinja2 HTML Templates
│   ├── base.html             # Layout master file
│   ├── home.html
│   ├── questions.html
│   ├── data.html
│   └── travel.html
│
└── static/                   # Static Assets
    ├── style.css             # Custom styling
    ├── wallpapers/           # Background images
    └── plots/                # Generated plots (ignored by Git)
