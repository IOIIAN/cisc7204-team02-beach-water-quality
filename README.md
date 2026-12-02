# Hong Kong Beach Water Quality & Rainfall Analysis (2021–2025)

**Course:** CISC7204  
**Class:** Class K  
**Team:** Team 02  

---

## 1. Project Overview

This repository contains the data processing pipelines, integrated datasets, exploratory data analysis (EDA) notebooks, and visualizations for our final project investigating the relationship between rainfall patterns, rainstorm warnings, and *E. coli* levels across Hong Kong beaches from 2021 to 2025 (March–October bathing seasons).

---

## 2. Repository & Submission Structure

```text
cisc7204-Class_K-Team_02-FinalProject Archive/
├── README.md                                              # Project overview, dataset descriptions, and setup guide
├── CODEBOOK.md                                            # Variable definitions, units, and coding rules (add if separate)
├── First-time handling/
│   ├── Data integration.ipynb                             # Notebook for cleaning and merging raw datasets
│   ├── data analysis.ipynb                                # Notebook for statistical & exploratory data analysis
│   ├── final_beach_water_quality_analysis_master.csv      # Master integrated dataset used for analysis
│   ├── Data/
│   │   ├── beach_historical_data_2021_2025_mar_oct.csv    # Historical beach water quality records (2021–2025)
│   │   ├── hk_daily_rainfall_2021_2025_mar_oct.csv        # Daily rainfall observations in Hong Kong (2021–2025)
│   │   ├── lcsd_beaches_facilities_converted.csv          # Beach locations, districts, and facility metadata
│   │   └── rainstorm_warnings_2021_20251.csv              # Historical rainstorm warning signal records (2021–2025)
│   └── Image/
│       ├── 01_annual_ecoli_linechart.png                  # Annual E. coli trend line chart
│       ├── 02_ecoli_histogram_boxplot.png                 # Distribution and outlier analysis of E. coli levels
│       ├── 03_rainfall_vs_ecoli_scatterplot.png           # Correlation between daily rainfall and E. coli counts
│       └── 04_district_season_bubble_heatmap.png          # District and seasonal E. coli bubble heatmap
└── Model Data/
    ├── create_official_charts.py                          # Python script to reproduce official project charts
    ├── epd_2021.csv                                       # Environmental Protection Department (EPD) 2021 records
    ├── epd_2022.csv                                       # Environmental Protection Department (EPD) 2022 records
    ├── epd_2023.csv                                       # Environmental Protection Department (EPD) 2023 records
    ├── epd_2024.csv                                       # Environmental Protection Department (EPD) 2024 records
    └── epd_2025.csv                                       # Environmental Protection Department (EPD) 2025 records
```

---

## 3. Dataset Descriptions

| File Name | Location | Short Description |
| :--- | :--- | :--- |
| `final_beach_water_quality_analysis_master.csv` | `First-time handling/` | Primary merged dataset combining beach *E. coli* measurements, district metadata, daily rainfall, and rainstorm warning indicators. |
| `beach_historical_data_2021_2025_mar_oct.csv` | `First-time handling/Data/` | Compiled beach water quality monitoring data covering the March–October bathing seasons from 2021 to 2025. |
| `hk_daily_rainfall_2021_2025_mar_oct.csv` | `First-time handling/Data/` | Daily precipitation records (in mm) across Hong Kong monitoring stations from March to October (2021–2025). |
| `lcsd_beaches_facilities_converted.csv` | `First-time handling/Data/` | Leisure and Cultural Services Department (LCSD) dataset detailing beach names, administrative districts, and public facilities. |
| `rainstorm_warnings_2021_20251.csv` | `First-time handling/Data/` | Hong Kong Observatory (HKO) historical records of Amber, Red, and Black rainstorm warning signals (2021–2025). |
| `epd_2021.csv` – `epd_2025.csv` | `Model Data/` | Annual raw water quality records sourced from the Environmental Protection Department (EPD) for individual years 2021 through 2025. |

---

## 4. Installation & Setup Guide

### Prerequisites
* **Python:** Version 3.9 or higher recommended
* **Jupyter:** Jupyter Notebook or JupyterLab (or VS Code with the Jupyter extension)

### Step 1: Clone or Extract the Project
If cloning from GitHub:
```bash
git clone <YOUR_PUBLIC_GITHUB_REPOSITORY_URL>
cd <REPOSITORY_FOLDER_NAME>
```
If using the submitted archive, unzip `cisc7204-Class_K-Team_02-FinalProject Archive.zip` and navigate into the extracted folder.

### Step 2: Create a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Required Dependencies
Install the standard data science and visualization libraries required to run the notebooks and scripts:
```bash
pip install pandas numpy matplotlib seaborn scipy jupyter
```

---

## 5. How to Test-Run the Work

1. **Data Integration (`Data integration.ipynb`):**
   * Launch Jupyter Notebook:
     ```bash
     jupyter notebook
     ```
   * Open `First-time handling/Data integration.ipynb` and run all cells (`Kernel -> Restart & Run All`) to verify how the raw CSV files in `Data/` are cleaned and merged into `final_beach_water_quality_analysis_master.csv`.

2. **Exploratory Data Analysis (`data analysis.ipynb`):**
   * Open `First-time handling/data analysis.ipynb` and run all cells to reproduce the statistical summaries and initial findings.

3. **Generate Official Visuals (`create_official_charts.py`):**
   * Navigate to the `Model Data/` directory and run the chart generation script:
     ```bash
     cd "Model Data"
     python create_official_charts.py
     ```

---

## 6. Key Visual Outputs

All generated figures are saved in `First-time handling/Image/`:
* **`01_annual_ecoli_linechart.png`**: Tracks year-over-year changes in mean/median *E. coli* counts across 2021–2025.
* **`02_ecoli_histogram_boxplot.png`**: Illustrates the skewness and distribution spread of *E. coli* measurements.
* **`03_rainfall_vs_ecoli_scatterplot.png`**: Examines the relationship between daily rainfall volume and bacterial levels.
* **`04_district_season_bubble_heatmap.png`**: Compares water quality variation across different Hong Kong districts and months/seasons.

---

## 7. Team & Repository Information

* **GitHub Repository:** `<INSERT_PUBLIC_GITHUB_URL_HERE>`
* **Codebook:** Please refer to `CODEBOOK.md` in the root directory for detailed field definitions and coding rules.
* GITHUB：https://github.com/IOIIAN/cisc7204-team02-beach-water-quality
