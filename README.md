# Sea Level Predictor

A Python data analysis and visualization project that analyzes global sea level changes and predicts future sea level rise up to the year 2050.

## 📌 Project Overview

This project uses historical sea level data to:

- Create a scatter plot of sea level changes over time
- Calculate a line of best fit using linear regression
- Predict sea level rise through 2050 using all available data
- Calculate another line of best fit using data from the year 2000 onward
- Compare the historical trend with the more recent rate of sea level rise

## 📊 Dataset

The dataset contains global average sea level change data from **1880 to 2014**.

The main columns used in this project are:

- `Year`
- `CSIRO Adjusted Sea Level`

## 📈 Visualization

The project creates a scatter plot with:

**X-axis:** Year

**Y-axis:** Sea Level (inches)

**Title:** Rise in Sea Level

Two lines of best fit are added:

1. A line based on the complete dataset.
2. A line based on data from 2000 onward.

Both lines are extended to the year **2050** to predict future sea level rise.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- SciPy
- Linear Regression

📚 Project Source

This project was completed as part of the freeCodeCamp Data Analysis with Python curriculum.
