# Project Codebook: Hong Kong Beach Water Quality & Rainfall Analysis (2021–2025)

**Course:** CISC7204  
**Class:** Class K  
**Team:** Team 02  

---

## 1. Overview

This codebook documents the variables, data types, measurement units, data sources, and encoding rules used across the raw and integrated datasets in our project. All datasets focus on Hong Kong gazetted beaches during the official bathing seasons (**March to October**) from **2021 to 2025**.

---

## 2. Primary Integrated Dataset (`final_beach_water_quality_analysis_master.csv`)

**Location:** `First-time handling/final_beach_water_quality_analysis_master.csv`  
**Description:** The master analytical dataset created by merging beach *E. coli* water quality measurements, LCSD beach metadata, daily rainfall observations, and HKO rainstorm warning records.

| Variable Name | Data Type | Unit / Format | Description & Coding Rules |
| :--- | :--- | :--- | :--- |
| `Date` | Date / String | `YYYY-MM-DD` | Date of water sample collection or daily weather observation (March–October, 2021–2025). |
| `Year` | Integer | `YYYY` | Calendar year of the observation (`2021` to `2025`). |
| `Month` | Integer | `1`–`12` (`3`–`10`) | Month of observation (`3` = March through `10` = October). |
| `Season` | Categorical | String | Bathing season phase classification (e.g., `Spring` [Mar–May], `Summer` [Jun–Aug], `Autumn` [Sep–Oct], or wet/dry season grouping used in analysis). |
| `Beach_Name` | String | Text | Official English name of the gazetted beach in Hong Kong (standardized across EPD and LCSD records). |
| `District` | Categorical | String | Administrative district in Hong Kong where the beach is located (e.g., `Southern`, `Islands`, `Sai Kung`, `Tsuen Wan`, `Tuen Mun`). |
| `E_coli` | Float / Integer | `counts / 100 mL` | Measured *Escherichia coli* (*E. coli*) concentration in beach water samples. Higher values indicate higher fecal bacterial contamination. |
| `Water_Quality_Grade` | Categorical | `1`, `2`, `3`, `4` | Hong Kong EPD Beach Water Quality Grading System based on geometric mean *E. coli* levels:<br>• **Grade 1 (Good):** $\le 24$ counts/100 mL<br>• **Grade 2 (Fair):** $25$–$180$ counts/100 mL<br>• **Grade 3 (Poor):** $181$–$610$ counts/100 mL<br>• **Grade 4 (Very Poor):** $> 610$ counts/100 mL (or $> 1,600$ single sample) |
| `Daily_Rainfall_mm` | Float | `mm` | Total daily rainfall recorded on the sample date (`0.0` indicates no measurable rainfall; trace amounts may be coded as `0.0` or `0.05`). |
| `Lagged_Rainfall_mm` | Float | `mm` | Cumulative rainfall over the preceding 1 to 3 days (`t-1` to `t-3`) prior to sampling, capturing runoff delay effects (if generated in feature engineering). |
| `Rainstorm_Warning` | Categorical / Binary | `None`, `Amber`, `Red`, `Black` (or `0`/`1`) | Highest Hong Kong Observatory (HKO) rainstorm warning signal issued on or immediately preceding the sample date:<br>• `None` (`0`): No warning issued<br>• `Amber`: Heavy rain exceeding $30\text{ mm/hour}$<br>• `Red`: Heavy rain exceeding $50\text{ mm/hour}$<br>• `Black`: Heavy rain exceeding $70\text{ mm/hour}$ |
| `Facility_Count` | Integer | Count | Total number of public amenities available at the beach (derived from LCSD metadata). |

*(Note: Depending on your exact column headers in `Data integration.ipynb`, minor naming variations such as `ecoli`, `rainfall`, or `district` map directly to the definitions above.)*

---

## 3. Source & Supporting Datasets

### 3.1 Historical Beach Water Quality (`beach_historical_data_2021_2025_mar_oct.csv` & `epd_2021.csv`–`epd_2025.csv`)
* **Locations:** `First-time handling/Data/` and `Model Data/`
* **Source:** Environmental Protection Department (EPD), HKSAR Government.
* **Key Fields:**
  * `Beach`: Name of the monitored gazetted beach.
  * `Sample Date`: Date the routine water sample was taken.
  * `E. coli (counts/100mL)`: Raw laboratory measurement of *E. coli* density.
  * `Grade`: Official EPD water quality grade (`1` to `4`).

### 3.2 Daily Rainfall Data (`hk_daily_rainfall_2021_2025_mar_oct.csv`)
* **Location:** `First-time handling/Data/hk_daily_rainfall_2021_2025_mar_oct.csv`
* **Source:** Hong Kong Observatory (HKO) Open Data.
* **Key Fields:**
  * `Date` (`Year`, `Month`, `Day`): Observation date.
  * `Station` / `District`: Meteorological station or regional rainfall gauge identifier.
  * `Rainfall (mm)`: 24-hour accumulated precipitation in millimeters (`mm`). Missing or trace values (`Trace`) are standardized to `0.0` or handled as `NaN` during cleaning.

### 3.3 Rainstorm Warning Signals (`rainstorm_warnings_2021_20251.csv`)
* **Location:** `First-time handling/Data/rainstorm_warnings_2021_20251.csv`
* **Source:** Hong Kong Observatory (HKO) Warning & Signal Database.
* **Key Fields:**
  * `Signal`: Warning tier (`Amber`, `Red`, `Black`).
  * `Start Time` / `End Time`: Timestamps when the warning signal was hoisted and cancelled (Hong Kong Time, `UTC+8`).
  * `Duration`: Total active duration of the warning event.

### 3.4 LCSD Beach Facilities (`lcsd_beaches_facilities_converted.csv`)
* **Location:** `First-time handling/Data/lcsd_beaches_facilities_converted.csv`
* **Source:** Leisure and Cultural Services Department (LCSD), HKSAR Government.
* **Key Fields:**
  * `Beach Name`: Official beach title used as the join key with EPD records.
  * `District`: Administrative district name.
  * `Latitude` / `Longitude`: Geographic coordinates (`WGS84`).
  * `Facilities`: Presence or count of amenities (e.g., changing rooms, shower facilities, toilets, refreshment kiosks, shark prevention nets, BBQ pits).

---

## 4. Data Cleaning & Preprocessing Rules

1. **Temporal Filtering:** Records outside the March–October bathing window (November–February) were excluded to ensure consistent seasonal comparison across 2021–2025.
2. **Name Standardization:** Beach names across EPD water quality tables and LCSD facility tables were trimmed of whitespace and standardized to resolve spelling/punctuation discrepancies before merging.
3. **Trace & Missing Values:** HKO rainfall entries marked as `"Trace"` were converted to `0.0` mm; records with missing *E. coli* measurements (e.g., closed beaches or cancelled sampling) were excluded from statistical aggregations.
4. **Outlier Handling:** Extreme *E. coli* spikes following heavy rainstorms were retained in the master dataset (`final_beach_water_quality_analysis_master.csv`) as valid environmental events and visualized using log scales or boxplots (`02_ecoli_histogram_boxplot.png`).