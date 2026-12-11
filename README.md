# final-proj
# Understanding Exoplanets Through Data

## Project Overview

This project explores patterns in exoplanet characteristics using data from the NASA Exoplanet Archive's Planetary Systems Composite Parameters (PSCompPars) dataset.

The goal is to investigate how exoplanet radius, mass, and orbital period relate to one another and how these characteristics vary across different discovery methods.

The project focuses on three research questions:

1. Do planet radius distributions differ between Transit and Radial Velocity discovery methods?
2. Is there a relationship between planetary mass and radius?
3. Do orbital period distributions differ between Transit and Radial Velocity discovery methods?

## Dataset

The original dataset contains 6,470 exoplanet records from the NASA Exoplanet Archive.

The project uses the following variables:

- `pl_name`: Name of the planet.
- `pl_rade`: Planet radius measured in Earth radii.
- `pl_bmasse`: Planet mass measured in Earth masses.
- `pl_orbper`: Orbital period measured in days.
- `discoverymethod`: Method used to discover the planet.
- `disc_year`: Year the planet was discovered.

The dataset is cleaned by removing records with missing required values, invalid measurements (zero or negative values), and duplicate planet names.

After cleaning, a reproducible sample of 400 planets is selected using a fixed random seed of 163.

## Required Libraries and Setup

This project uses Python 3 and the following libraries:

- pandas
- matplotlib
- seaborn
- scipy

### 1. Download the Project

Clone the GitHub repository or download the project files.

Make sure `exoplanet_data.csv` is located in the same directory as the Python files.

### 2. Set Up the Python Environment

Create and activate a virtual environment if one is not already available.

For Windows PowerShell:

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Required Libraries

With the virtual environment activated, run:

```bash
pip install -r requirements.txt
```

The `requirements.txt` file contains the required Python libraries.

## Project Files

| File | Description |
|---|---|
| `analysis.py` | Performs the statistical analyses for the three research questions, generates visualizations, and displays the results. |
| `data_processing.py` | Reads the dataset, removes missing and invalid records, removes duplicate planets, and selects a reproducible sample of 400 planets. |
| `test_analysis.py` | Tests the statistical analysis functions and verifies that all three visualization files are generated. |
| `test_data_processing.py` | Tests the data cleaning and sampling functions in `data_processing.py`. |
| `exoplanet_data.csv` | Dataset containing the original exoplanet records. |
| `requirements.txt` | Lists the Python libraries required to run the project. |
| `README.md` | Provides project information and instructions for reproducing the results. |

## How to Run the Project

Make sure the virtual environment is activated and the terminal is located in the project directory.

### 1. Run the Main Analysis

Execute:

```bash
python analysis.py
```

This will:

- Read the exoplanet dataset using `data_processing.py`.
- Clean the dataset and select a reproducible sample of 400 planets.
- Display descriptive statistics and discovery method counts.
- Perform the three statistical analyses.
- Generate and save the three main visualizations.

The generated visualization files are:

- `radius_by_method.png`
- `mass_vs_radius.png`
- `orbital_period_by_method.png`

These files are saved in the current project directory. Running the analysis again will overwrite existing files with the same names.

### 2. Run the Project Tests

To test the data processing functions, execute:

```bash
python test_data_processing.py
```

To test the statistical analysis and visualization functions, execute:

```bash
python test_analysis.py
```

Both test files should complete without assertion errors.

## Statistical Methods

The project uses the following statistical methods:

- **Kruskal-Wallis test:** Used to compare planet radius and orbital period distributions between Transit and Radial Velocity discovery methods.
- **Spearman rank correlation:** Used to measure the relationship between planetary mass and radius.

A significance level of 0.05 is used to interpret the statistical test results.

## Results

The analysis identified the following patterns:

- Planet radius distributions differed significantly between Transit and Radial Velocity discoveries.
- Planet mass and radius showed a very strong positive relationship.
- Orbital period distributions also differed significantly between Transit and Radial Velocity discoveries.

These findings suggest that observed exoplanet characteristics vary across discovery methods. Detection biases and differences in sample sizes should also be considered when interpreting the results.

For detailed statistical results, visualizations, and interpretations, refer to the final project report.

## Additional Notes

- The random seed of 163 is used to make sample selection reproducible.
- The dataset must remain in the same directory as the Python files because the code reads it using a relative file path.
- Run all commands from the project directory.
- `analysis.py` automatically imports and uses `data_processing.py`; there is no need to run the data processing module separately.

