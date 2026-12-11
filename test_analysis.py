
"""
Tests for the exoplanet analysis module.
Tina Dey
CSE 163 - Autumn 2026
"""

import pandas as pd
import analysis
import os


def make_test_data():
    """Create a small dataset for testing statistical analysis."""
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
        "pl_rade": [1, 2, 3, 4, 5, 6],
        "pl_bmasse": [1, 4, 9, 16, 25, 36],
        "pl_orbper": [2, 3, 4, 20, 30, 40]
    })


def test_radius():
    """Test that the radius statistical test returns valid results."""
    data = make_test_data()

    result = analysis.test_radius(data)

    assert 0 <= result.pvalue <= 1
    assert result.statistic >= 0


def test_period():
    """Test that the orbital period test returns valid results."""
    data = make_test_data()

    result = analysis.test_period(data)

    assert 0 <= result.pvalue <= 1
    assert result.statistic >= 0


def test_mass_radius():
    """Test that the mass-radius correlation returns valid results."""
    data = make_test_data()

    result = analysis.test_mass_radius(data)

    assert 0 <= result.pvalue <= 1

    # The test data has a perfectly increasing mass-radius relationship.
    assert result.statistic == 1.0

def test_create_visualizations():
    """Test that all three visualization files are created."""
    data = make_test_data()

    analysis.create_visualizations(data)

    assert os.path.exists("radius_by_method.png")
    assert os.path.exists("mass_vs_radius.png")
    assert os.path.exists("orbital_period_by_method.png")


def main():
    """Run all statistical analysis tests."""
    test_radius()
    print("Radius analysis test passed!")

    test_period()
    print("Orbital period analysis test passed!")

    test_mass_radius()
    print("Mass-radius analysis test passed!")
    test_create_visualizations()
    print("Visualization tests passed!")



if __name__ == "__main__":
    main()
