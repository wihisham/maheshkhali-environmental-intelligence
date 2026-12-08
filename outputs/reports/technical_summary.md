# Technical Summary

**Project:** Maheshkhali Environmental Intelligence  
**Author:** Washiul Istiak Hisham  
**Affiliation:** Department of Electrical and Electronic Engineering (EEE), Bangladesh University of Engineering and Technology (BUET), Dhaka, Bangladesh.

## Methods

Sentinel-2 Surface Reflectance Harmonized imagery was processed in Google Earth Engine. Seasonal composites cover 1 January–1 May in 2021, 2023 and 2025. Cloud and shadow masking used the Scene Classification Layer. Features were B2, B3, B4, B8, NDVI and NDWI. ESA WorldCover 2021 labels were remapped to Vegetation, Water, Built-up, Agriculture and Bare Land.

A Random Forest classifier used 300 trees, balanced class weights and random state 42. Evaluation used a stratified random 80/20 train-test split.

## Model performance

Overall test accuracy: **62.33%** (300 test samples).

| Class | Precision | Recall | F1 |
|---|---:|---:|---:|
| Vegetation | 0.69 | 0.62 | 0.65 |
| Water | 0.70 | 0.83 | 0.76 |
| Built-up | 0.60 | 0.67 | 0.63 |
| Agriculture | 0.51 | 0.52 | 0.51 |
| Bare Land | 0.62 | 0.48 | 0.54 |

## Area estimates (km²)

| Class | 2021 | 2023 | 2025 |
|---|---:|---:|---:|
| Vegetation | 79.337 | 81.048 | 72.536 |
| Water | 71.572 | 87.698 | 84.728 |
| Built-up | 42.646 | 39.846 | 46.548 |
| Agriculture | 66.239 | 61.932 | 61.778 |
| Bare Land | 53.594 | 42.865 | 47.797 |

The common classified raster footprint is 313.389 km²; it is not necessarily the official administrative area of Maheshkhali.

## Interpretation and limitations

Net area differences from 2021 to 2025 are: Vegetation −6.801 km², Water +13.156 km², Built-up +3.902 km², Agriculture −4.460 km² and Bare Land −5.797 km².

These are preliminary model-based estimates. Reference labels are from ESA WorldCover 2021, while the main feature imagery includes 2025 observations. A model trained on 2025 features was applied to 2021 and 2023 imagery, creating temporal domain-shift risk. Random splitting does not provide independent spatial validation and spatial autocorrelation may inflate apparent performance. The simplified legend, seasonal/tidal variability and absence of independent field validation further limit interpretation.

The results are not independently verified historical ground truth. Further work should use year-specific reference labels, spatial cross-validation and independent accuracy assessment.