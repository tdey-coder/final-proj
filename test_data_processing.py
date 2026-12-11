
"""
Tests for the exoplanet data processing module.
Tina Dey
CSE 163 - Autumn 2026
"""

import pandas as pd
import data_processing


def make_test_data():
    """Create a small dataset for testing data processing."""
    return pd.DataFrame({
        "pl_name": [
            "Planet A", "Planet B", "Planet C", "Planet D",
            "Planet E", "Planet F", "Planet G", "Planet H",
            "Planet A"
        ],
        "discoverymethod": [
            "Transit", "Transit", "Transit", "Transit",
            "Radial Velocity", "Radial Velocity",
            "Radial Velocity", "Radial Velocity", "Transit"
        ],
        "disc_year": [2000, 2001, 2002, 2003, 2004,
                      2005, 2006, 2007, 2000],
        "pl_rade": [1, 2, 3, 4, 5, 6, 7, 8, 1],
        "pl_bmasse": [1, 4, 9, 16, 25, 36, 49, 64, 1],
        "pl_orbper": [2, 3, 4, 5, 20, 30, 40, -5, 2]
    })


def test_clean_data():
    """Test that invalid and duplicate rows are removed."""
    data = make_test_data()

    cleaned = data_processing.clean_data(data)

    assert len(cleaned) == 7
    assert cleaned["pl_name"].is_unique
    assert cleaned.isna().sum().sum() == 0

    assert (cleaned["pl_rade"] > 0).all()
    assert (cleaned["pl_bmasse"] > 0).all()
    assert (cleaned["pl_orbper"] > 0).all()


def test_select_sample():
    """Test that sampling returns the correct number of rows."""
    data = data_processing.clean_data(make_test_data())

    sample = data_processing.select_sample(data, n=4)

    assert len(sample) == 4

    # Check that the same random seed produces the same sample.
    second_sample = data_processing.select_sample(data, n=4)

    assert sample.equals(second_sample)

    # Check that smaller datasets are not unnecessarily sampled.
    full_sample = data_processing.select_sample(data, n=10)

    assert len(full_sample) == len(data)


def main():
    """Run all data processing tests."""
    test_clean_data()
    print("Data cleaning tests passed!")

    test_select_sample()
    print("Data sampling tests passed!")


if __name__ == "__main__":
    main()
