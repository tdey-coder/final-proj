
"""
CSE 163 Final Project
Testing Program
Tina Dey
Autumn 2026

This program tests the data processing and analysis functions.
"""

import pandas as pd
import data_processing
import analysis


def make_test_data():
    """Create a small dataset for testing."""
    return pd.DataFrame({
        "pl_name": [
            "Planet A", "Planet B", "Planet C",
            "Planet D", "Planet E", "Planet F"
        ],
        "discoverymethod": [
            "Transit", "Transit", "Transit",
            "Radial Velocity", "Radial Velocity",
            "Radial Velocity"
        ],
        "disc_year": [2000, 2001, 2002, 2003, 2004, 2005],
        "pl_rade": [1, 2, 3, 10, 11, 12],
        "pl_bmasse": [1, 4, 9, 100, 121, 144],
        "pl_orbper": [2, 3, 4, 20, 30, 40]
    })


def test_clean_data():
    """Test that data cleaning removes invalid rows."""
    data = make_test_data()

    data.loc[0, "pl_rade"] = None
    data.loc[1, "pl_bmasse"] = -1
    data.loc[2, "pl_orbper"] = 0

    cleaned = data_processing.clean_data(data)

    assert len(cleaned) == 3
    assert cleaned["pl_name"].is_unique
    assert cleaned.isna().sum().sum() == 0


def test_select_sample():
    """Test that sampling returns the requested number of rows."""
    data = make_test_data()

    sample = data_processing.select_sample(data, n=4)

    assert len(sample) == 4

    second_sample = data_processing.select_sample(data, n=4)

    assert sample.equals(second_sample)


def test_statistical_tests():
    """Test that statistical functions return valid results."""
    data = make_test_data()

    radius_result = analysis.test_radius(data)
    period_result = analysis.test_period(data)
    correlation_result = analysis.test_mass_radius(data)

    assert 0 <= radius_result.pvalue <= 1
    assert 0 <= period_result.pvalue <= 1
    assert 0 <= correlation_result.pvalue <= 1

    assert correlation_result.statistic == 1.0


def main():
    """Run all tests."""
    test_clean_data()
    print("Cleaning tests passed!")

    test_select_sample()
    print("Sampling tests passed!")

    test_statistical_tests()
    print("Statistical tests passed!")

    print()
    print("All project tests passed!")


if __name__ == "__main__":
    main()
