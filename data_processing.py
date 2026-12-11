
"""
CSE 163 Final Project
Data Processing Module
Tina Dey
Autumn 2026

This module loads, cleans, and selects a sample of exoplanet data.
"""

import pandas as pd


def read_data():
    """Read the exoplanet data from the CSV file."""
    return pd.read_csv(
        "exoplanet_data.csv",
        comment="#",
        usecols=[
            "pl_name",
            "pl_rade",
            "pl_bmasse",
            "pl_orbper",
            "discoverymethod",
            "disc_year"
        ]
    )


def clean_data(data):
    """Remove rows with missing or invalid measurements."""
    required_columns = [
        "pl_name",
        "discoverymethod",
        "disc_year",
        "pl_rade",
        "pl_bmasse",
        "pl_orbper"
    ]

    clean = data.dropna(subset=required_columns)

    clean = clean[
        (clean["pl_rade"] > 0) &
        (clean["pl_bmasse"] > 0) &
        (clean["pl_orbper"] > 0)
    ]

    clean = clean.drop_duplicates(subset="pl_name")

    return clean


def select_sample(data, n=400):
    """Select up to n planets using a fixed random seed."""
    if len(data) > n:
        sample = data.groupby(
            "discoverymethod",
            group_keys=False
        ).sample(
            frac=n / len(data),
            random_state=163
        )

        sample = sample.sample(
            n=n,
            random_state=163
        )
    else:
        sample = data.copy()

    return sample
