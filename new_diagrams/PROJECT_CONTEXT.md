# Project Context & Artifact Inventory: Water Consumption and Conservation Analysis

This document describes the structure, verified data sources, code, visualizations, and observed metrics present in the repository so any downstream writer or agent has complete factual context when asked to draft specific sections.

---

## 1. Project Overview & Metadata

- **Title:** Water Consumption and Conservation Analysis (Data Exploration and Visualization Mini Project)
- **Repository:** `https://github.com/Aditya-Manish-Paradkar/DEV-Mini-Project`
- **Team Members:**
  - Vedant M (`1WA24CS325`)
  - Aditya Manish Paradkar (`1WN24CS020`)
  - Aditya Sharma (`1WN24CS021`)
  - Alok G S (`1WN24CS030`)
- **Problem Framing (from `new_diagrams/DEV-Presentation.pdf`, Slide 2):**
  - Rapid urbanization and population growth in Indian cities are straining limited water resources through inefficient usage and wastage.
  - Exploratory Data Analysis (EDA) across 20,000+ records and official government datasets evaluating Domestic, Agricultural, Industrial, and Commercial usage alongside groundwater, rainfall, temperature, and conservation metrics by state, river basin, and city.

---

## 2. Data Sources & Repository Datasets

### External Source URLs (cited on Slide 14 of `new_diagrams/DEV-Presentation.pdf`)
1. `https://www.data.gov.in/catalog/water-consumption-data`
2. `https://www.kaggle.com/datasets/harshitashibe24/state-wise-ground-water-resources-of-india`
3. `https://www.kaggle.com/datasets/jayazalte/indian-water-dataset`
4. `https://ieee-dataport.org/node/8760`
5. `https://nwdp.nwic.gov.in/`

### Verified Local Data Files (in `new_diagrams/` and root)

| File | Dimensions | Key Columns / Structure | Notes |
|------|-----------|------------------------|-------|
| `new_diagrams/water_consumption_india_20000.xlsx` (sheet `in`; also `water_consumption_india_20000.csv` in root) | `20,000` rows × `14` cols | `Date` (`2019-01-01` to `2025-12-01`), `City`, `Area`, `Household_ID`, `Water_Consumption_Liters`, `Days_in_Billing_Period`, `Temperature_C`, `Rainfall_mm`, `Season`, `Current_Charges_INR`, `Cost_per_1000L_INR`, `Rate_Class`, `Meter_Type`, `Reading_Estimated` | Cities: `Delhi` (`3,369`), `Mumbai` (`3,360`), `Pune` (`3,352`), `Chennai` (`3,324`), `Bengaluru` (`3,314`), `Hyderabad` (`3,281`). Seasons: `Monsoon`, `Summer`, `Winter`, `Post-Monsoon`. Rate classes: `Domestic` (`12,574`), `Apartment/Multistoried` (`5,222`), `Commercial` (`2,204`). |
| `new_diagrams/India_Water_Dataset.xlsx` | 4 sheets:<br>- `Master dataset`: `671` × `11`<br>- `State groundwater`: `36` × `15`<br>- `Basin resources`: `24` × `7`<br>- `Sources and notes`: `10` × `3` | National, state, and river-basin indicators (`Water demand` 2025/2050 Low & High projections, `Per capita water availability`, `Groundwater recharge`, `Extraction stage – Total (%)`, basin precipitation/ETN/availability) | Official CWC / CGWB / India Data Insights summary workbook. |
| `india_water_consumption_conservation_dataset.csv` (also in `new_diagrams/`) | `965` rows × `44` cols | Multi-topic schema (`record_id`, `dataset`, `record_type`, `topic`, `geography_level`, `geography_name`, `river_basin`, `state_ut`, `sector`, `programme`, `year_start`, `year_end`, `precipitation_bcm`, `water_availability_bcm`, `groundwater_recharge_bcm`, `groundwater_extraction_bcm`, `metric_name`, `metric_value`, etc.) | `15` datasets including `cwc_basin_historical`, `cwc_methodology_parameters` (`urban_domestic_demand_norm`: `140` LPCD, `rural_domestic_demand_norm`: `70` LPCD), `cgwb_state_groundwater_2025`, and `india_water_conservation_programmes`. |
| `india_water_consumption_conservation_dataset_huhu.csv` (also in `new_diagrams/`) | `2,121` rows × `18` cols | `record_id`, `dataset`, `topic`, `geography_level`, `geography_name`, `year`, `period`, `metric`, `value_numeric`, `value_text`, `unit`, `sector`, `scenario`, `measure_status`, `source_name`, `source_locator`, `source_url`, `notes` | `25` datasets including `sector_water_demand_projection`, `per_capita_availability` (`2021`: `1,573`, `2031`: `1,446`, `2041`: `1,356`, `2051`: `1,300` m³/person/year), `india_rainfall_monthly`, and `groundwater_resources_2024`/`2025`. |
| `india_water_consumption_conservation_dataset_lala.csv` (also in `new_diagrams/`) | `836` rows × `13` cols | `record_id`, `dataset`, `geography_level`, `geography_name`, `year`, `reference_period`, `indicator`, `value`, `unit`, `source_organization`, `source_document`, `source_url`, `notes` | `18` datasets including `first_census_of_water_bodies` (`2,355,055` rural vs. `69,485` urban water bodies), `jal_shakti_abhiyan_catch_the_rain_works` (`total_water_related_works` across 36 States/UTs), and `groundwater_resources_2025`. |

---

## 3. Code & Visualization Inventory

### A. `new_diagrams/new-diagrams.ipynb` (Current Verified-Data Visualization Notebook)
Reproduces all 13 presentation diagrams from `new_diagrams/DEV-Presentation.pdf` using **only** the verified datasets above, styled consistently with the **Indigo / Periwinkle / Dark Navy** theme (`#5551FF` primary indigo, `#322EC7` deep indigo, `#8582FF` soft periwinkle, `#B5B3FF` soft lavender, `#E4E3FF` pale lavender, `#1E1B4B` dark navy text) at `300` DPI. Includes a pure-Python `zipfile` XML fallback in `read_xlsx_sheets()` so it runs in Colab or locally even without `openpyxl`. Outputs are saved to `new_diagrams/output_charts/`:

1. **`01_area_type_pie_blue_bg.png` (Slide 1):** Pie chart on `#5551FF` canvas comparing Urban (`140 LPCD`, `66.7%`) vs. Rural (`70 LPCD`, `33.3%`) domestic water demand norms (`cwc_methodology_parameters`).
2. **`02_sector_breakdown_donut.png` (Slide 3, Left):** Donut chart of 2025 High Projection water demand by sector (`843 BCM` total: Irrigation `611 BCM` / `72.5%`, Other `70 BCM` / `8.3%`, Industry `67 BCM` / `7.9%`, Drinking water `62 BCM` / `7.4%`, Energy `33 BCM` / `3.9%`) from `India_Water_Dataset.xlsx`.
3. **`03_trend_of_consumption.png` (Slide 3, Right):** Grouped bar chart of YoY % change in mean consumption (`2021–2024`) across `Commercial`, `Apartment/Multistoried`, and `Domestic` rate classes from `water_consumption_india_20000.xlsx`.
4. **`04_correlation_heatmap.png` (Slide 5):** Pearson correlation matrix (`vmin=-1`, `vmax=1`, diverging red-white-indigo colormap) across 6 numeric variables in `water_consumption_india_20000.xlsx` (`Water_Consumption_Liters` vs. `Current_Charges_INR` `r = 0.73`, `Current_Charges_INR` vs. `Cost_per_1000L_INR` `r = 0.84`, `Water_Consumption_Liters` vs. `Cost_per_1000L_INR` `r = 0.41`, `Temperature_C` `r = 0.07`, `Rainfall_mm` `r = -0.05`, `Days_in_Billing_Period` `r = 0.03`).
5. **`05_city_season_heatmap.png` (Slide 6):** `City` × `Season` mean `Daily_Consumption_Liters` (`Water_Consumption_Liters / Days_in_Billing_Period`) from `water_consumption_india_20000.xlsx`:
   - **Hyderabad:** Summer `3,880`, Monsoon `2,414`, Post-Monsoon `2,841`, Winter `2,586` L/d
   - **Delhi:** Summer `3,242`, Monsoon `2,114`, Post-Monsoon `2,452`, Winter `2,284` L/d
   - **Mumbai:** Summer `3,239`, Monsoon `2,198`, Post-Monsoon `2,300`, Winter `2,337` L/d
   - **Bengaluru:** Summer `3,186`, Monsoon `2,033`, Post-Monsoon `2,323`, Winter `2,345` L/d
   - **Chennai:** Summer `3,131`, Monsoon `2,041`, Post-Monsoon `2,378`, Winter `2,163` L/d
   - **Pune:** Summer `2,754`, Monsoon `1,702`, Post-Monsoon `1,939`, Winter `1,937` L/d
6. **`06_temp_vs_consumption_log.png` (Slide 7):** Scatter plot + OLS linear trendline of `Temperature_C` vs. `Water_Consumption_Liters` (base-10 log Y-axis) across all 20,000 records in `water_consumption_india_20000.xlsx`.
7. **`07_annual_radial_blue_bg.png` (Slide 8):** 12-month polar/radar chart on `#5551FF` canvas comparing scaled monthly rainfall harvest potential vs. scaled monthly water consumption from `water_consumption_india_20000.xlsx`.
8. **`08_state_extraction_stage.png` (Slide 9):** Bar chart (indigo heat ramp) of Stage of Groundwater Extraction (%) for the top 21 States/UTs from `India_Water_Dataset.xlsx` (`State groundwater`).
9. **`09_works_vs_extraction_scatter.png` (Slide 10, Left):** Scatter plot of `total_water_related_works` vs. `stage_of_groundwater_extraction` across 36 States/UTs from `india_water_consumption_conservation_dataset_lala.csv`.
10. **`10_monthly_cycle_line.png` (Slide 10, Right):** 12-month dual line chart (2025) of scaled rainfall harvest potential vs. scaled water consumption from `water_consumption_india_20000.xlsx`.
11. **`11_area_type_boxplot.png` (Slide 11, Left):** Log-scale boxplot of enumerated water bodies per State/UT by Area Type (`Urban` vs. `Rural`) from `first_census_of_water_bodies` in `india_water_consumption_conservation_dataset_lala.csv`.
12. **`12_per_capita_availability_trend.png` (Slide 11, Right):** Line plot of annual average per-capita water availability (`1,573` in 2021 to `1,300` m³/person/year in 2051) from `india_water_consumption_conservation_dataset_huhu.csv`.
13. **`13_state_conservation_works.png` (Slide 12):** Bar chart (indigo heat ramp) of total water conservation works (`Jal Shakti Abhiyan: Catch the Rain`) for the top 21 States/UTs from `india_water_consumption_conservation_dataset_lala.csv`.

### B. Exploratory & Legacy Notebooks / Scripts
- **`new_diagrams/new-A-DEV.ipynb`**: Exploratory EDA notebook loading and concatenating all 5 verified datasets with 10 exploratory `seaborn`/`matplotlib` plots.
- **`new_diagrams/new-B-Dev.ipynb`**: Exploratory EDA notebook on `india_water_consumption_conservation_dataset.csv` covering preprocessing, IQR outlier treatment, univariate/bivariate/multivariate analysis, and 10 project objectives.
- **`diagrams.ipynb` / `new_diagrams/old-diagrams.ipynb`** and **`heatmaps.ipynb` / `new_diagrams/old-heatmaps.ipynb`** (plus `correlation_heatmap.py`, `city_season_heatmap.py`): Version 1 notebooks that established the `#5551FF` / `#1E1B4B` indigo visual theme (the standalone `old-diagrams.ipynb` cells used v1 placeholder arrays, which are now superseded by `new_diagrams/new-diagrams.ipynb`).

---

## 4. Presentation Deck Structure (`new_diagrams/DEV-Presentation.pdf`)

- **Slide 1:** Title ("Water Consumption and Conservation Analysis"), Team Members table, Area Type pie chart.
- **Slide 2:** Problem Statement (Escalating Urban Demand, Data-Driven Diagnosis across 20,000+ records, Multi-Dimensional Scope).
- **Slide 3:** Sector-Wise Water Consumption Donut & Multi-Period Trend Bar Chart.
- **Slide 4:** Trend Callouts (Dominant Driver, Consumption Growth, Decreasing Consumption).
- **Slide 5:** Multivariate Correlation Heatmap (Consumption, Climate & Billing).
- **Slide 6:** City × Season Average Daily Water Consumption Heatmap.
- **Slide 7:** Temperature vs. Water Consumption (Log Scale) scatter plot.
- **Slide 8:** Annual Cycle Polar Chart (Conservation / Rainfall Harvest Potential vs. Total Consumption).
- **Slide 9:** State-Wise Consumption / Extraction Bar Chart.
- **Slide 10:** Left: Consumption / Extraction vs. Conservation Works scatter plot. Right: Monthly Cycle line chart.
- **Slide 11:** Left: Area Type (Urban vs. Rural) boxplot. Right: Annual Average Water Availability Per Capita line chart.
- **Slide 12:** State-Wise Total Conservation Savings / Works bar chart.
- **Slide 13:** Takeaways (Demand Concentration & Thermal Volatility, Seasonal Harvest Dependency, Geographic Scale vs. Urban Density).
- **Slide 14:** Sources of Data (5 URLs) & Thank You.
