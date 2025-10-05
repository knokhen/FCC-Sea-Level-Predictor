import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    ln1 = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    plt.plot(range(1880, 2051, 1), ln1.slope * range(1880, 2051, 1) + ln1.intercept)

    # Create second line of best fit
    ln2 = linregress(
        df[df["Year"] >= 2000]["Year"],
        df[df["Year"] >= 2000]["CSIRO Adjusted Sea Level"],
    )
    plt.plot(range(2000, 2051, 1), ln2.slope * range(2000, 2051, 1) + ln2.intercept)

    # Add labels and title
    plt.title("Rise in Sea Level")
    plt.ylabel("Sea Level (inches)")
    plt.xlabel("Year")

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig("sea_level_plot.png")
    return plt.gca()

