# maheshkhali-environmental-intelligence
Satellite-Based Machine Learning for Land Cover Classification and Environmental Change Detection in Maheshkhali Island, Bangladesh.
# Maheshkhali Environmental Intelligence

### Satellite-Based Machine Learning for Land Cover Classification and Environmental Change Detection in Maheshkhali Island, Bangladesh

**Author:** Washiul Istiak Hisham  
**Affiliation:** Department of Electrical and Electronic Engineering, Bangladesh University of Engineering and Technology (BUET), Dhaka, Bangladesh.

---

## Overview

Maheshkhali Environmental Intelligence is a geospatial machine learning research project focused on land-cover classification and environmental change detection in Maheshkhali Island, Bangladesh.

The project integrates Sentinel-2 satellite imagery, Google Earth Engine, spectral indices, and a Random Forest classifier to investigate spatial and temporal land-cover patterns across three observation years: 2021, 2023, and 2025.

The research explores the potential of satellite-based machine learning for supporting environmental monitoring and conservation-oriented decision-making in coastal island environments.

## Research Question

How can satellite imagery and machine learning be used to classify land cover and monitor environmental changes in Maheshkhali Island, Bangladesh?

## Objectives

- Develop a satellite-based land-cover classification workflow.
- Apply machine learning to classify five major land-cover categories.
- Examine land-cover patterns across 2021, 2023, and 2025.
- Quantify estimated changes in land-cover areas.
- Explore the potential of geospatial intelligence for environmental monitoring.

## Study Area

Maheshkhali Island, located in Cox's Bazar District, Bangladesh, is the geographical focus of this study.

## Technologies

- Google Earth Engine
- Sentinel-2 Surface Reflectance Harmonized
- Python
- Google Colab
- GeoPandas / geemap
- NumPy and Pandas
- Scikit-learn
- Random Forest
- Rasterio
- Streamlit
- Plotly

## Methodology

The workflow consists of the following stages:

1. Study area delineation using administrative boundary data.
2. Sentinel-2 image collection and seasonal compositing.
3. Cloud and shadow masking using the Scene Classification Layer.
4. Spectral feature extraction using B2, B3, B4, and B8.
5. Calculation of NDVI and NDWI.
6. Reference-label preparation using ESA WorldCover 2021.
7. Stratified training sample extraction.
8. Random Forest model training and evaluation.
9. Multi-year land-cover classification.
10. Area estimation and land-cover transition analysis.

### Land-Cover Classes

| Class ID | Category |
|---|---|
| 0 | Vegetation |
| 1 | Water |
| 2 | Built-up |
| 3 | Agriculture |
| 4 | Bare Land |

## Model Performance

The Random Forest classifier achieved an overall test accuracy of **62.33%**.

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Vegetation | 0.69 | 0.62 | 0.65 |
| Water | 0.70 | 0.83 | 0.76 |
| Built-up | 0.60 | 0.67 | 0.63 |
| Agriculture | 0.51 | 0.52 | 0.51 |
| Bare Land | 0.62 | 0.48 | 0.54 |

The results indicate moderate classification performance and highlight the need for further independent validation.

## Preliminary Multi-Year Results

Estimated land-cover area (km²):

| Land Cover | 2021 | 2023 | 2025 |
|---|---:|---:|---:|
| Vegetation | 79.34 | 81.05 | 72.54 |
| Water | 71.57 | 87.70 | 84.73 |
| Built-up | 42.65 | 39.85 | 46.55 |
| Agriculture | 66.24 | 61.93 | 61.78 |
| Bare Land | 53.59 | 42.86 | 47.80 |

The common classified analysis footprint is approximately 313.389 km². This represents the common classified raster area, not necessarily the official administrative area of Maheshkhali Island.

### Estimated Net Change (2021–2025)

- Vegetation: −6.80 km²
- Water: +13.16 km²
- Built-up: +3.90 km²
- Agriculture: −4.46 km²
- Bare Land: −5.80 km²

These values are preliminary model-based estimates and should not be interpreted as independently verified environmental changes.

## Repository Structure

```text
maheshkhali-environmental-intelligence/
│
├── README.md
├── LICENSE
├── requirements.txt
│
├── notebooks/
│   └── Maheshkhali_Environmental_Intelligence.ipynb
│
├── app/
│   ├── app.py
│   └── assets/
│
├── data/
│   └── README.md
│
├── models/
│   └── README.md
│
├── outputs/
│   ├── maps/
│   ├── graphs/
│   └── reports/
│
└── docs/
    └── research_report.pdf
```



## Dashboard

A Streamlit dashboard is included in `app/` for exploring the preliminary multi-year area estimates and net-change results.

Run locally:

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

Optional research figures can be placed in `app/assets/`. See [app/README.md](app/README.md) for the expected filenames and interpretation notes.

## Repository Status

The repository includes the project documentation and dashboard source. The original Colab notebook, final author-approved research report, and generated map/figure assets still need to be added by the author. Large GeoTIFFs, model binaries, and private Earth Engine credentials should not be committed.

## Scientific Limitations

The findings should be interpreted with caution:

- Reference labels were derived from ESA WorldCover 2021, while the principal feature dataset includes 2025 imagery.
- The model was trained using 2025 features and applied to 2021 and 2023 imagery, introducing potential temporal domain shift.
- Random train-test splitting does not provide independent spatial validation.
- The five-category land-cover legend simplifies some natural land-cover types.
- Seasonal and tidal variability may influence spectral characteristics.
- Independent field-based validation has not yet been conducted.

Further work should include year-specific reference datasets, spatial cross-validation, and independent accuracy assessment.

## Data and Reproducibility

The project uses Google Earth Engine for satellite data processing and Python for machine learning and geospatial analysis.

Large satellite rasters, training datasets, and model files may not be included in this repository because of storage and distribution constraints. Data access and reproducibility instructions will be documented separately.

Google Earth Engine authentication and a valid project configuration are required to reproduce the satellite processing workflow.

## Research References

1. Breiman, L. (2001). Random Forests. *Machine Learning*, 45, 5–32. https://doi.org/10.1023/A:1010933404324
2. Gorelick, N., et al. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*. https://doi.org/10.1016/j.rse.2017.06.031
3. ESA WorldCover. (2021). Global Land Cover Products. https://esa-worldcover.org/
4. European Space Agency. Sentinel-2 Mission. https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-2

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgement

The project uses publicly available satellite data and geospatial resources provided by the European Space Agency, ESA WorldCover, and Google Earth Engine.
