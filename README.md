🍎 Dash Fruit Data Visualization App

This repository contains a basic Dash web application built with Python, Pandas, and Plotly.
The app displays an interactive bar chart comparing fruit amounts across different cities.

📊 Project Overview

This project demonstrates how to:

Create a web app using Dash

Structure a simple Dash layout using HTML components

Visualize data using Plotly Express

Use Pandas to manage data

The app shows grouped bar charts of fruit quantities for two cities: San Francisco and Panama.

🛠️ Technologies Used

Python

Dash

Plotly Express

Pandas

📁 Data Used

The dataset is created directly in the code using a Pandas DataFrame and includes:

Fruit type

Amount

City

This makes the project easy to understand and modify for beginners.

▶️ How to Run the App
1. Install required libraries
pip install dash pandas plotly

2. Run the app
python app.py

3. Open in your browser

Visit:

http://127.0.0.1:8050/

📈 App Features

Grouped bar chart comparing fruit amounts

Color-coded bars by city

Clean and simple layout

Interactive Plotly graph

🧠 Code Explanation (High Level)

A Dash app instance is created using Dash()

A Pandas DataFrame stores fruit data

plotly.express.bar() creates a grouped bar chart

The layout is built using html.Div, html.H1, and dcc.Graph

The graph is rendered in the browser

📸 What You’ll See

A title labeled “Graph”

A short description

An interactive bar chart showing fruit amounts by city
