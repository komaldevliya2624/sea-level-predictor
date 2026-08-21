import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


df = pd.read_csv("epa-sea-level.csv")


def draw_plot():
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # Line of best fit using all data
    slope, intercept, r_value, p_value, std_err = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    years = pd.Series(range(1880, 2051))

    line = slope * years + intercept

    ax.plot(years, line)

    # Line of best fit using data from 2000 onward
    df_recent = df[df["Year"] >= 2000]

    slope_2000, intercept_2000, r_value, p_value, std_err = linregress(
        df_recent["Year"],
        df_recent["CSIRO Adjusted Sea Level"]
    )

    years_2000 = pd.Series(range(2000, 2051))

    line_2000 = slope_2000 * years_2000 + intercept_2000

    ax.plot(years_2000, line_2000)

    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    return ax

