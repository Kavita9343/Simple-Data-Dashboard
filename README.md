🌟 Overview: Simple Data Dashboard
🧩 Purpose

This app is an interactive data exploration tool built using Streamlit, Pandas, and Matplotlib.
It allows users to upload a CSV file, analyze, filter, and visualize data — all within a simple, browser-based dashboard.

⚙️ Key Features
---
📁 File Upload

Users can upload any .csv dataset.

Automatically reads and loads the data into a Pandas DataFrame.

👀 Data Preview

Displays the first few rows (df.head()).

Helps users quickly verify that their file is uploaded correctly.

📋 Data Summary

Shows descriptive statistics (df.describe()).

Gives insights into data distribution (mean, min, max, std, etc.).

🔍 Filter Functionality

Users can choose a column and filter the dataset by specific values.

Great for focusing on particular categories or subsets of data.

📈 Data Visualization

Interactive section to plot line charts.

Users choose which columns represent the X-axis and Y-axis.

Generates a clean Streamlit line chart dynamically based on filtered data.

🖼️ Workflow
---
Upload a CSV file

View data preview and summary

Select a column to filter by

Choose X and Y columns for visualization

Click “Generate Plot” to view the line chart

🧠 Technologies Used
---
Streamlit → For interactive UI and dashboard framework

Pandas → For data manipulation and analysis

Matplotlib → For data visualization (handled through Streamlit’s charting functions)

