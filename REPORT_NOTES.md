# DEV Mini Project — Report Reference Notes

> **Note:** Use this as a reference sheet and write all explanations in your own words in the final report.

---

## 1. Repository & Dataset Links

- **GitHub Repository:** https://github.com/Aditya-Manish-Paradkar/DEV-Mini-Project
- **Team Members:**
  - Vedant M (`1WA24CS325`)
  - Aditya Manish Paradkar (`1WN24CS020`)
  - Aditya Sharma (`1WN24CS021`)
  - Alok G S (`1WN24CS030`)

### Dataset Source Links
1. **data.gov.in — Water Consumption Data:** https://www.data.gov.in/catalog/water-consumption-data
2. **Kaggle — State-Wise Ground Water Resources of India:** https://www.kaggle.com/datasets/harshitashibe24/state-wise-ground-water-resources-of-india
3. **Kaggle — Indian Water Dataset:** https://www.kaggle.com/datasets/jayazalte/indian-water-dataset
4. **IEEE DataPort:** https://ieee-dataport.org/node/8760
5. **National Water Informatics Centre (NWIC):** https://nwdp.nwic.gov.in/

### Local Dataset Files in Repo
- `water_consumption_india_synthetic_20000.csv` (`20,000` rows × `14` columns)
- `india_water_consumption_conservation_dataset.csv` (`965` rows × `44` columns)
- `india_water_consumption_conservation_dataset_huhu.csv` (`2,121` rows × `18` columns)
- `india_water_consumption_conservation_dataset_lala.csv` (`836` rows × `13` columns)

---

## 2. The 10 Objectives & How They Are Shown

| # | Objective | Analysis Type | How It Is Shown in the Project |
|---|-----------|---------------|-------------------------------|
| 1 | **Data Cleaning & Standardization:** Handle missing values, duplicate records, invalid entries, data types, and outliers across the water datasets. | Preprocessing | Data cleaning section + before/after summary tables (see Section 3 below). |
| 2 | **Sector-Wise Consumption Share:** Quantify how total water demand is split across Domestic, Agricultural, Industrial, and Commercial sectors. | Univariate | **Slide 3 — Donut Chart** (`water_consumption_indigo.png`): Domestic `59%`, Agricultural `16%`, Industrial `14%`, Commercial `11%`. |
| 3 | **Urban vs. Rural Demand Disparity:** Compare total water consumption between urban and rural areas. | Univariate | **Slide 1 — Pie Chart** (`urban_rural_pie_blue_bg.png`): Urban `91.0%` vs. Rural `9.0%`. |
| 4 | **Multi-Period Sectoral Growth Trends:** Evaluate period-over-period growth and contraction across the four sectors. | Bivariate | **Slides 3–4 — Grouped Bar Chart** (`trend_of_consumption_indigo.png`): Agricultural demand peaks at `+0.44%`, while Industrial shows a `-0.17%` mean reduction. |
| 5 | **State-Wise Per-Capita Consumption (LPD):** Rank Indian states by average daily per-capita water consumption and contrast water-abundant vs. drier regions. | Bivariate | **Slide 7 — Bar Chart** (`state_per_capita_lpd_indigo_heat.png`): Assam (`86.6` LPD) and Kerala (`84.8` LPD) vs. Rajasthan (`40.3` LPD) and Punjab (`37.4` LPD). |
| 6 | **Temperature vs. Water Consumption:** Analyze how ambient temperature relates to total water consumption and identify thermal outlier clusters. | Bivariate | **Slide 5 — Log-Scale Scatter Plot + Trendline** (`temp_vs_consumption_log_indigo.png`): Gradual baseline rise (`~27B` to `~43B` L) with extreme outliers up to `278B` L in `20°C–34°C`. |
| 7 | **Seasonal Cycle of Demand vs. Savings:** Compare monthly total consumption against conservation savings across the annual cycle. | Bivariate | **Slides 6 & 8 — Radial & Dual Line Charts** (`annual_radial_blue_bg.png`): Savings peak at `9.5L` in Jul–Aug monsoon and drop to `5.5L` in February. |
| 8 | **Impact & Scale of Conservation Projects:** Assess how project count and area type (urban vs. rural) influence per-capita usage caps, per-project yields, and state-level savings. | Bivariate | **Slide 8** (scatter: `8+` projects cap peak usage `<105` LPD), **Slide 9** (boxplot: Urban median `~36M` L vs. Rural `~2M` L), **Slide 10** (`state_water_savings_all_labeled.png`: Maharashtra `586B` L, UP `448B` L). |
| 9 | **Multi-Year Water Availability Trend:** Track the annual progression of per-capita water availability from 2018 to 2023. | Univariate (Time-Series) | **Slide 9 — Line Chart**: Steady rise from `82.69` LPD (2018) to `83.51` LPD (2023). |
| 10 | **Multivariate Climate, Billing & City Seasonality:** Measure joint correlations among consumption, temperature, rainfall, billing days, and charges, and compare seasonal daily demand across cities. | Multivariate | **`correlation_heatmap.py`** (`correlation_heatmap_indigo.png`) & **`city_season_heatmap.py`** (`city_season_heatmap_indigo.png`). |

---

## 3. How Missing Values & Duplicates Are Handled

### A. `water_consumption_india_synthetic_20000.csv` (`20,000` rows, `14` columns)
- **Duplicates:**
  - **Detected:** `300` exact duplicate rows (`df.duplicated().sum() == 300`).
  - **How handled:** Removed exact duplicates with `df = df.drop_duplicates()`, reducing the dataset cleanly from `20,000` rows to `19,700` unique rows without losing distinct household/billing records.
- **Missing Values:**
  - **Detected:** `1,980` missing values, all isolated in a single categorical column: `Reading_Estimated` (`Y`/`N` flag). All numeric and key categorical columns (`City`, `Season`, `Water_Consumption_Liters`, `Temperature_C`, `Rainfall_mm`, `Current_Charges_INR`, etc.) have `0` nulls.
  - **How handled:** Since `Reading_Estimated` is a non-numeric status flag (`~9.9%` missing), rows should **not** be dropped (which would discard valid consumption/climate data). Instead, impute missing entries with `'Unknown'` or the column mode (`df['Reading_Estimated'].fillna('Unknown')` or `.fillna(df['Reading_Estimated'].mode()[0])`).

### B. Government / Multi-Topic CSVs
- `india_water_consumption_conservation_dataset.csv` (`965` rows × `44` cols): `0` exact duplicates; `23,940` nulls spread across `32` metric-specific columns.
- `india_water_consumption_conservation_dataset_huhu.csv` (`2,121` rows × `18` cols): `0` exact duplicates; `7,370` nulls spread across `8` columns.
- `india_water_consumption_conservation_dataset_lala.csv` (`836` rows × `13` cols): `0` exact duplicates; `21` nulls only in `source_url`.
- **How handled:**
  - **Duplicates:** Verified `0` exact duplicates across all three files (`df.duplicated().sum() == 0`), so no rows needed removal.
  - **Missing Values:** The nulls in the 44-column and 18-column files are **structural** (each row corresponds to a different `topic`/`record_type`, such as basin water availability vs. groundwater extraction vs. well counts, so columns belonging to other topics are intentionally blank). Dropping rows with `df.dropna()` would wipe out the entire dataset. Instead:
    1. Keep structural nulls as `NaN` during storage.
    2. Filter by `topic` / `record_type` and apply `dropna(subset=[target_metric])` only on the specific metric column(s) being plotted or summarized.
    3. For `source_url` (`21` nulls in `..._lala.csv`), fill with `'Not Provided'` (`fillna('Not Provided')`) if needed for metadata display.
