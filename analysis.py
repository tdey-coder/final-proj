
"""
CSE 163 Final Project
Exoplanet Analysis Module
Tina Dey
Autumn 2026

This module analyzes exoplanet data using statistical tests
and visualizations to investigate three research questions.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import data_processing


def test_radius(sample_data):
    """Compare planet radius distributions by discovery method."""
    transit_radius = sample_data[
        sample_data["discoverymethod"] == "Transit"
    ]["pl_rade"]

    radial_radius = sample_data[
        sample_data["discoverymethod"] == "Radial Velocity"
    ]["pl_rade"]

    return stats.kruskal(transit_radius, radial_radius)


def test_period(sample_data):
    """Compare orbital period distributions by discovery method."""
    transit_period = sample_data[
        sample_data["discoverymethod"] == "Transit"
    ]["pl_orbper"]

    radial_period = sample_data[
        sample_data["discoverymethod"] == "Radial Velocity"
    ]["pl_orbper"]

    return stats.kruskal(transit_period, radial_period)


def test_mass_radius(sample_data):
    """Measure the relationship between planet mass and radius."""
    return stats.spearmanr(
        sample_data["pl_rade"],
        sample_data["pl_bmasse"]
    )


def create_visualizations(sample_data):
    """Create visualizations for the three research questions."""

    # Planet radius by discovery method
    sns.boxplot(
        data=sample_data,
        x="pl_rade",
        y="discoverymethod"
    )

    plt.title("Planet Radius by Discovery Method")
    plt.xlabel("Planet Radius (Earth Radii)")
    plt.ylabel("Discovery Method")
    plt.tight_layout()
    plt.savefig("radius_by_method.png")
    plt.close()

    # Planet mass versus radius
    sns.scatterplot(
        data=sample_data,
        x="pl_rade",
        y="pl_bmasse"
    )

    plt.title("Planet Mass vs. Planet Radius")
    plt.xlabel("Planet Radius (Earth Radii)")
    plt.ylabel("Planet Mass (Earth Masses)")
    plt.tight_layout()
    plt.savefig("mass_vs_radius.png")
    plt.close()

    # Orbital period by discovery method
    sns.boxplot(
        data=sample_data,
        x="pl_orbper",
        y="discoverymethod"
    )

    plt.title("Orbital Period by Discovery Method")
    plt.xlabel("Orbital Period (Days)")
    plt.ylabel("Discovery Method")
    plt.tight_layout()
    plt.savefig("orbital_period_by_method.png")
    plt.close()


def main():
    """Run the exoplanet analysis."""

    # Load and prepare the dataset
    data = data_processing.read_data()
    cleaned_data = data_processing.clean_data(data)
    sample_data = data_processing.select_sample(cleaned_data)

    print("Number of planets in the sample:")
    print(len(sample_data))

    # Descriptive statistics
    print()
    print("Descriptive statistics:")
    print(
        sample_data[
            ["pl_rade", "pl_bmasse", "pl_orbper"]
        ].describe()
    )

    print()
    print("Discovery method counts:")
    print(sample_data["discoverymethod"].value_counts())

    # Create visualizations
    print()
    print("Creating visualizations...")
    create_visualizations(sample_data)
    print("Visualizations saved successfully!")

    # Research Question 1
    print()
    print("Research Question 1: Planet Radius by Discovery Method")

    radius_result = test_radius(sample_data)

    print("Kruskal-Wallis statistic:", radius_result.statistic)
    print("P-value:", radius_result.pvalue)

    if radius_result.pvalue < 0.05:
        print("Reject the null hypothesis.")
    else:
        print("Fail to reject the null hypothesis.")

    # Research Question 2
    print()
    print("Research Question 2: Planet Mass vs. Planet Radius")

    correlation_result = test_mass_radius(sample_data)

    print("Spearman correlation:", correlation_result.statistic)
    print("P-value:", correlation_result.pvalue)

    if correlation_result.pvalue < 0.05:
        print("Reject the null hypothesis.")
    else:
        print("Fail to reject the null hypothesis.")

    # Research Question 3
    print()
    print("Research Question 3: Orbital Period by Discovery Method")

    period_result = test_period(sample_data)

    print("Kruskal-Wallis statistic:", period_result.statistic)
    print("P-value:", period_result.pvalue)

    if period_result.pvalue < 0.05:
        print("Reject the null hypothesis.")
    else:
        print("Fail to reject the null hypothesis.")


if __name__ == "__main__":
    main()
