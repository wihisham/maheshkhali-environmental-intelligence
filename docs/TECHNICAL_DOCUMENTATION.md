# Technical Documentation

**Project:** Maheshkhali Environmental Intelligence  
**Author:** Washiul Istiak Hisham  
**Affiliation:** Department of Electrical and Electronic Engineering (EEE), Bangladesh University of Engineering and Technology (BUET), Dhaka, Bangladesh.  
**Study area:** Maheshkhali Island, Cox's Bazar, Bangladesh  
**Analysis years:** 2021, 2023 and 2025

## 1. System overview

This repository contains a research prototype for satellite-based land-cover classification and preliminary environmental change analysis. Google Earth Engine is used for satellite data preparation; Python and Scikit-learn are used for model development and evaluation; geospatial raster processing is used for area and transition analysis; and Streamlit presents selected outputs in an interactive dashboard.

## 2. Workflow architecture

| Stage | Input | Processing | Output |
|---|---|---|---|
| Study area | Administrative boundary data | Define region of interest in Earth Engine | Study-area geometry |
| Satellite data | Sentinel-2 SR Harmonized | Seasonal filtering, cloud and shadow masking | Annual median composites |
| Feature engineering | B2, B3, B4, B8 | Calculate NDVI and NDWI | Six-feature image stack |
| Reference data | ESA WorldCover 2021 v200 | Remap source legend | Five generalized labels |
| Model | Sampled feature vectors | Random Forest, 300 trees | Trained classifier |
| Evaluation | Held-out test samples | Stratified random 80:20 split | Accuracy and class metrics |
| Change analysis | Classified annual rasters | Area totals and transition matrix | CSV tables and figures |
| Presentation | CSV and image outputs | Streamlit dashboard | Interactive web app |

## 3. Data and model configuration

- **Satellite collection:** `COPERNICUS/S2_SR_HARMONIZED`
- **Seasonal window:** 1 January–1 May for 2021, 2023 and 2025.
- **Scene-level cloud filter:** cloud percentage below 40.
- **Pixel-level masking:** selected Scene Classification Layer (SCL) classes.
- **Predictors:** B2 (blue), B3 (green), B4 (red), B8 (near-infrared), NDVI and NDWI.
- **Reference labels:** ESA WorldCover 2021 v200.
- **Classes:** Vegetation, Water, Built-up, Agriculture and Bare Land.
- **Sampling:** 1,500 target samples; one duplicate removed; 1,499 retained.
- **Split:** 1,199 training samples and 300 test samples.
- **Classifier:** Random Forest, 300 trees, balanced class weights, random_state=42.

The source legend was generalized: tree cover, shrubland, grassland and mangroves were grouped as Vegetation; permanent water and herbaceous wetland as Water; cropland as Agriculture; built-up as Built-up; and bare/sparse vegetation as Bare Land.

## 4. Model evaluation

Overall test accuracy is **62.33%** on 300 test samples.

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Vegetation | 0.69 | 0.62 | 0.65 |
| Water | 0.70 | 0.83 | 0.76 |
| Built-up | 0.60 | 0.67 | 0.63 |
| Agriculture | 0.51 | 0.52 | 0.51 |
| Bare Land | 0.62 | 0.48 | 0.54 |

This is a random holdout estimate, not an independent spatial or temporal accuracy assessment.

## 5. Results and output files

The common classified raster footprint is **313.389 km²**. It represents the common valid analysis footprint and should not be interpreted as the official administrative area of Maheshkhali.

| Class | 2021 (km²) | 2023 (km²) | 2025 (km²) |
|---|---:|---:|---:|
| Vegetation | 79.337 | 81.048 | 72.536 |
| Water | 71.572 | 87.698 | 84.728 |
| Built-up | 42.646 | 39.846 | 46.548 |
| Agriculture | 66.239 | 61.932 | 61.778 |
| Bare Land | 53.594 | 42.865 | 47.797 |

Net model-derived area differences from 2021 to 2025: Vegetation −6.801 km²; Water +13.156 km²; Built-up +3.902 km²; Agriculture −4.460 km²; Bare Land −5.797 km².

Key tabular artifacts:

- `outputs/reports/landcover_area_2021_2023_2025.csv`
- `outputs/reports/landcover_net_change_2021_2025.csv`
- `outputs/reports/landcover_transition_matrix_2021_2025_km2.csv`
- `outputs/reports/classification_metrics.csv`
- `outputs/reports/technical_summary.md`

Key visual artifacts:

- `outputs/graphs/LandCover_Comparison_2021_2025.png`
- `outputs/graphs/LandCover_Net_Change_2021_2025.png`
- `outputs/graphs/LandCover_Transition_Heatmap_2021_2025.png`
- `outputs/maps/Maheshkhali_Environmental_Change_Map_2021_2025.png`

## 6. Repository structure

- `app/`: Streamlit application, dependencies and dashboard assets.
- `data/`: data-source and handling notes.
- `docs/`: research report and technical documentation.
- `models/`: model artifact documentation.
- `notebooks/`: original workflow notebook and cleaned submission notebook.
- `outputs/maps/`: classified rasters and map figures.
- `outputs/graphs/`: comparison, net-change and transition figures.
- `outputs/reports/`: CSV results and technical summary.

Large raw datasets, Earth Engine credentials and private account files must not be committed. Serialized model artifacts are not included unless separately documented and reviewed.

## 7. Run the dashboard locally

Python 3.11 or later is recommended.

```bash
git clone https://github.com/wihisham/maheshkhali-environmental-intelligence.git
cd maheshkhali-environmental-intelligence
pip install -r requirements.txt
streamlit run app/app.py
```

The dashboard reads the stored table and image assets from `app/assets/`. It presents existing project outputs and does not retrain the classifier.

## 8. Reproduce the research workflow

1. Open `notebooks/Maheshkhali_Environmental_Intelligence_Submission.ipynb` in Google Colab.
2. Authenticate with Google Earth Engine and select an authorized Google Cloud Project.
3. Mount Google Drive if retaining the notebook's Drive-based paths.
4. Run cells sequentially and verify each Earth Engine export task.
5. Update local Drive paths and project settings for the user's own environment where necessary.
6. Review the generated tables, maps and metrics against the report before publishing.

Never commit Earth Engine tokens, service-account keys or private account files.

## 9. Scientific limitations and interpretation

- ESA WorldCover 2021 labels were used, while the principal feature imagery includes 2025 observations.
- A model trained on 2025 features was applied to 2021 and 2023 imagery, introducing temporal domain-shift risk.
- Random train-test splitting does not ensure spatial independence; spatial autocorrelation may inflate apparent performance.
- The generalized five-class legend reduces ecological detail.
- Seasonal and tidal variability can affect spectral signatures.
- Independent field validation and accuracy-adjusted area estimation have not been completed.

All class areas and transitions are **preliminary model-based estimates**, not verified historical ground truth. They should not be used alone for regulatory or other high-stakes decisions.

## 10. Recommended next validation steps

1. Collect temporally matched reference labels for each target year.
2. Use spatial block validation or geographically separated test samples.
3. Validate maps using field observations or suitable high-resolution reference imagery.
4. Estimate class-specific uncertainty and accuracy-adjusted area.
5. Test seasonal composites and tidal context.
6. Preserve dataset versions, processing parameters, model metadata and map provenance.

## 11. References

1. Breiman, L. (2001). Random forests. *Machine Learning*, 45, 5–32. https://doi.org/10.1023/A:1010933404324
2. Gorelick, N., et al. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*, 202, 18–27. https://doi.org/10.1016/j.rse.2017.06.031
3. Zanaga, D., et al. (2022). ESA WorldCover 10 m 2021 v200. https://doi.org/10.5281/zenodo.7254221
4. European Space Agency. Sentinel-2: Facts and figures. https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-2/Facts_and_figures
