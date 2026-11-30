# Project Context & Artifact Inventory: Water Consumption and Conservation Analysis

This document describes the structure, data sources, code, visualizations, and observed metrics present in the repository so any downstream writer or agent has complete factual context when asked to draft specific sections.

---

## 1. Project Overview & Metadata

- **Title:** Water Consumption and Conservation Analysis (Data Exploration and Visualization Mini Project)
- **Repository:** `https://github.com/Aditya-Manish-Paradkar/DEV-Mini-Project`
- **Team Members:**
  - Vedant M (`1WA24CS325`)
  - Aditya Manish Paradkar (`1WN24CS020`)
  - Aditya Sharma (`1WN24CS021`)
  - Alok G S (`1WN24CS030`)
- **Problem Framing (from `DEV-Presentation.pdf`, Slide 2):**
  - Rapid urbanization and population growth in Indian cities are straining limited water resources through inefficient usage and wastage.
  - Exploratory Data Analysis (EDA) across 20,000+ records and official government datasets evaluating Domestic, Agricultural, Industrial, and Commercial usage alongside groundwater, rainfall, temperature, and conservation metrics by state, district, and city.

---

## 2. Data Sources & Repository Datasets

### External Source URLs (cited on Slide 12 of `DEV-Presentation.pdf`)
1. `https://www.data.gov.in/catalog/water-consumption-data`
2. `https://www.kaggle.com/datasets/harshitashibe24/state-wise-ground-water-resources-of-india`
3. `https://www.kaggle.com/datasets/jayazalte/indian-water-dataset`
4. `https://ieee-dataport.org/node/8760`
5. `https://nwdp.nwic.gov.in/`

### Local Data Files

| File | Dimensions | Key Columns / Structure | Data Quality Profile (Observed) |
|------|-----------|------------------------|---------------------------------|
| `water_consumption_india_synthetic_20000.csv` (converted from `water_consumption_india_synthetic_20000.xlsx`, sheet `in`) | `20,000` rows × `14` cols | `Date`, `City`, `Area`, `Household_ID`, `Water_Consumption_Liters`, `Days_in_Billing_Period`, `Temperature_C`, `Rainfall_mm`, `Season`, `Current_Charges_INR`, `Cost_per_1000L_INR`, `Rate_Class`, `Meter_Type`, `Reading_Estimated` | `300` exact duplicate rows (`19,700` unique rows). `1,980` missing values, all in `Reading_Estimated` (`0` nulls in numeric, city, or season columns). Cities: `Bengaluru`, `Chennai`, `Delhi`, `Hyderabad`, `Mumbai`, `Pune`. Seasons: `Summer`, `Monsoon`, `Post-Monsoon`, `Winter`. Rate classes: `Domestic`, `Apartment/Multistoried`, `Commercial`. |
| `india_water_consumption_conservation_dataset.csv` | `965` rows × `44` cols | Long/multi-topic schema (`record_id`, `dataset`, `record_type`, `topic`, `geography_level`, `geography_name`, `river_basin`, `state_ut`, `sector`, `programme`, `year_start`, `year_end`, `period_label`, `precipitation_bcm`, `water_availability_bcm`, `groundwater_recharge_bcm`, `groundwater_extraction_bcm`, `groundwater_extraction_stage_pct`, `per_capita_availability_m3_year`, `wells_analysed`, `wells_showing_rise_pct`, `wells_showing_fall_pct`, `metric_name`, `metric_value`, etc.) | `0` exact duplicates. `23,940` structural nulls across `32` topic-specific metric columns (blank where a row belongs to a different `topic`/`record_type`). |
| `india_water_consumption_conservation_dataset_huhu.csv` | `2,121` rows × `18` cols | `record_id`, `dataset`, `topic`, `geography_level`, `geography_name`, `year`, `period`, `metric`, `value_numeric`, `value_text`, `unit`, `sector`, `scenario`, `measure_status`, `source_name`, `source_locator`, `source_url`, `notes` | `0` exact duplicates. `7,370` structural nulls across `8` columns. |
| `india_water_consumption_conservation_dataset_lala.csv` | `836` rows × `13` cols | `record_id`, `dataset`, `geography_level`, `geography_name`, `year`, `reference_period`, `indicator`, `value`, `unit`, `source_organization`, `source_document`, `source_url`, `notes` | `0` exact duplicates. `21` nulls, all in `source_url`. |

### Data Handling Notes
- **Excel Conversion:** `water_consumption_india_synthetic_20000.xlsx` (single sheet `in`) was exported to `water_consumption_india_synthetic_20000.csv` via LibreOffice (`20,001` lines including header).
- **Duplicates:** `300` exact duplicates in `water_consumption_india_synthetic_20000.csv` are removable via `drop_duplicates()`; the three government CSVs contain `0` exact duplicates.
- **Missing Values:** In `water_consumption_india_synthetic_20000.csv`, only the categorical `Reading_Estimated` flag has nulls (`1,980`), allowing imputation (`'Unknown'` or mode) without dropping consumption/climate rows. In the multi-topic government CSVs, nulls are structural across `topic`/`record_type`, so analysis filters by `topic` and drops nulls only on the target metric column(s).

---

## 3. Code & Visualization Inventory

All custom charts use a consistent indigo/periwinkle palette (`#5551FF` primary indigo, `#8582FF` / `#B5B3FF` periwinkle, `#E4E3FF` pale lavender, `#1E1B4B` dark navy text) rendered at `300` DPI with `matplotlib` (and `numpy` / `pandas`).

### A. `diagrams.ipynb` (8 Matplotlib Cells, `nbformat` 4.5)
1. **Cell `4x2dGDjhoF4X` — Sector Breakdown Donut Chart (`water_consumption_indigo.png`)**
   - Shares: Domestic `59%`, Agricultural `16%`, Industrial `14%`, Commercial `11%`.
2. **Cell `k-ub2PXZpe9g` — Multi-Period Sectoral Trend Bar Chart (`trend_of_consumption_indigo.png`)**
   - 4 periods across `Industrial`, `Commercial`, `Agricultural`, `Domestic`.
   - Key values: Agricultural peaks at `+0.44%` in Period 2; Industrial shows `-0.17%` in Periods 1 & 4, `+0.10%` in Period 2, `-0.44%` in Period 3 (`-0.17%` mean reduction noted on Slide 4).
3. **Cell `qUpx1PQcuUbk` — Urban vs. Rural Pie Chart (`urban_rural_pie_blue_bg.png`)**
   - Shares: Urban `91.0%`, Rural `9.0%` on a `#5551FF` background.
4. **Cell `U2QszySgy3ra` — Annual Cycle Polar/Radar Chart (`annual_radial_blue_bg.png`)**
   - 12-month cycle comparing `Scaled Monthly Total Water Consumption` (`8.58L–9.50L`) vs. `Conservation Savings` (`5.48L` in Feb to `9.50L` in Jul, `9.30L` in Aug).
5. **Cell `0pYhR9LI1uaZ` — State-Wise Total Water Savings Bar Chart (`state_water_savings_all_labeled.png`)**
   - 21 states in Billion Liters, indigo heat ramp: led by Maharashtra (`586B`), Uttar Pradesh (`448B`), West Bengal (`356B`), Karnataka (`327B`), down to Uttarakhand (`63B`), Himachal Pradesh (`47B`), Delhi (`33B`).
6. **Cell `yuFWcf1A45EA` — State-Wise Per-Capita Consumption (LPD) Bar Chart (`state_per_capita_lpd_indigo_heat.png`)**
   - 21 states in Liters Per Capita Per Day (LPD): highest in Assam (`86.6`), Kerala (`84.8`), West Bengal (`72.7`); lowest in Haryana (`42.8`), Rajasthan (`40.3`), Punjab (`37.4`).
7. **Cell `ntqdEw7l61kp` — Temperature vs. Consumption Linear Scatter (`temp_vs_consumption_scatter_indigo.png`)**
   - Banded district/area records (`6°C–39°C`) with a linear trendline rising gradually from `~27B` L (`6°C`) to `~43B` L (`39°C`), and peak outlier clusters (`250B–278B` L) in `20°C–34°C`.
8. **Cell `yfPDsVwt7Je1` — Temperature vs. Consumption Log-Scale Scatter (`temp_vs_consumption_log_indigo.png`)**
   - Same data plotted on a base-10 logarithmic Y-axis (`1B` to `400B` L) to separate dense lower/mid bands from extreme `278B` L outliers.

### B. `heatmaps.ipynb`, `correlation_heatmap.py`, and `city_season_heatmap.py`
1. **`correlation_heatmap.py` → `correlation_heatmap_indigo.png`**
   - Pearson correlation matrix (`vmin=-1`, `vmax=1`, diverging red-white-indigo colormap) across 6 numeric variables in `water_consumption_india_synthetic_20000.csv`:
     - `Water_Consumption_Liters` vs. `Current_Charges_INR`: `r = 0.73` (`0.728`)
     - `Current_Charges_INR` vs. `Cost_per_1000L_INR`: `r = 0.84` (`0.838`)
     - `Water_Consumption_Liters` vs. `Cost_per_1000L_INR`: `r = 0.41` (`0.413`)
     - `Water_Consumption_Liters` vs. `Temperature_C`: `r = 0.07` (`0.073`)
     - `Water_Consumption_Liters` vs. `Rainfall_mm`: `r = -0.05` (`-0.052`)
     - `Water_Consumption_Liters` vs. `Days_in_Billing_Period`: `r = 0.03` (`0.033`)
2. **`city_season_heatmap.py` → `city_season_heatmap_indigo.png`**
   - `City` × `Season` matrix of mean `Daily_Consumption_Liters` (`Water_Consumption_Liters / Days_in_Billing_Period`) sorted by overall city mean (descending):
     - **Hyderabad:** Summer `3,880`, Monsoon `2,415`, Post-Monsoon `2,841`, Winter `2,586` L/day
     - **Delhi:** Summer `3,242`, Monsoon `2,114`, Post-Monsoon `2,452`, Winter `2,284` L/day
     - **Mumbai:** Summer `3,239`, Monsoon `2,198`, Post-Monsoon `2,300`, Winter `2,337` L/day
     - **Bengaluru:** Summer `3,186`, Monsoon `2,033`, Post-Monsoon `2,323`, Winter `2,345` L/day
     - **Chennai:** Summer `3,131`, Monsoon `2,041`, Post-Monsoon `2,378`, Winter `2,163` L/day
     - **Pune:** Summer `2,754`, Monsoon `1,702`, Post-Monsoon `1,939`, Winter `1,937` L/day

---

## 4. Presentation Deck Inventory (`DEV-Presentation.pdf` / `DEV-Presentation.pptx`)

- **Slide 1:** Title ("Water Consumption and Conservation Analysis"), Team Members table, Urban (`91%`) vs. Rural (`9%`) pie chart.
- **Slide 2:** Problem Statement (Escalating Urban Demand, Data-Driven Diagnosis across 20,000+ records, Multi-Dimensional Scope).
- **Slide 3:** Sector-Wise Water Consumption Donut (`59%` Domestic, `16%` Agri, `14%` Ind, `11%` Comm) & 4-Period Trend Bar Chart.
- **Slide 4:** Trend Callouts (`59%` Domestic driver, `+0.44%` Agricultural demand growth, `-0.17%` mean Industrial reduction).
- **Slide 5:** Temperature vs. Consumption (Log Scale) scatter plot + notes on `~27B–43B` L baseline rise and `278B` L outliers in `20°C–34°C`.
- **Slide 6:** Annual Cycle Polar Chart (Consumption `9.2–9.5L` vs. Conservation Savings `5.5L` Feb to `9.5L` Jul–Aug).
- **Slide 7:** State-Wise Average Per-Capita Consumption (LPD) bar chart (Assam `86.6`, Kerala `84.8` vs. Rajasthan `40.3`, Punjab `37.4`).
- **Slide 8:** Left: Water Consumption Per Capita vs. Conservation Projects Count (`8+` projects cap peak below `105` LPD, `~70` LPD at `10` projects; bimodal split `~20–60` vs. `~70–125` LPD). Right: Monthly Conservation Savings vs. Scaled Consumption line chart.
- **Slide 9:** Left: Boxplot of Water Saving per Project by Area Type (Urban median `~36M` L vs. Rural median `~2M` L). Right: Annual Average Water Availability Per Capita line chart (`82.69` LPD in 2018 to `83.51` LPD in 2023, `+1.0%` net gain over 5 years).
- **Slide 10:** State-Wise Total Water Savings bar chart (Maharashtra `586B`, UP `448B`, down to Delhi `33B`).
- **Slide 11:** Takeaways (Demand Concentration & Thermal Volatility, Seasonal Harvest Dependency, Geographic Scale vs. Urban Density).
- **Slide 12:** Sources of Data (5 URLs) & Thank You.
