# Maheshkhali Environmental Intelligence

**Satellite-Based Machine Learning for Land Cover Classification and Environmental Change Detection in Maheshkhali Island, Bangladesh**

**Author**

<p align="left">
  <img src="app/assets/IMG-20261201-WA0199~4.jpg" alt="Portrait of Washiul Istiak Hisham" width="150" />
</p>

**Washiul Istiak Hisham**  
Department of Electrical and Electronic Engineering (EEE), Bangladesh University of Engineering and Technology (BUET), Dhaka, Bangladesh.

[![Live Dashboard](https://img.shields.io/badge/Live%20Dashboard-Open%20App-brightgreen?logo=streamlit)](https://maheshkhali-environmental-intelligence-jqsnhgtpxfjnktj9xbt84y.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Live dashboard

Explore the interactive project dashboard:

**[Open Maheshkhali Environmental Intelligence](https://maheshkhali-environmental-intelligence-jqsnhgtpxfjnktj9xbt84y.streamlit.app/)**

The dashboard presents the preliminary land-cover estimates, model evaluation, methodology and generated visual outputs.

## Project overview

This project combines Sentinel-2 Surface Reflectance Harmonized imagery, Google Earth Engine, spectral indices and a Random Forest classifier to examine model-derived land-cover patterns in Maheshkhali Island for 2021, 2023 and 2025.

**Research question:** How can satellite imagery and machine learning be used to classify land cover and monitor environmental changes in Maheshkhali Island, Bangladesh?

## Methodology

1. Study-area delineation using administrative boundary data.
2. Sentinel-2 seasonal composites for 1 January–1 May in 2021, 2023 and 2025.
3. Cloud and shadow masking using the Scene Classification Layer.
4. Feature extraction: B2, B3, B4, B8, NDVI and NDWI.
5. Reference labels derived from ESA WorldCover 2021 and remapped into five simplified classes.
6. Random Forest classification with 300 estimators, balanced class weights and random state 42.
7. Stratified random 80/20 train-test evaluation, multi-year classification, area estimation and transition analysis.

**Land-cover classes:** Vegetation, Water, Built-up, Agriculture and Bare Land.

## Model performance

Overall test accuracy: **62.33%** on 300 test samples.

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Vegetation | 0.69 | 0.62 | 0.65 |
| Water | 0.70 | 0.83 | 0.76 |
| Built-up | 0.60 | 0.67 | 0.63 |
| Agriculture | 0.51 | 0.52 | 0.51 |
| Bare Land | 0.62 | 0.48 | 0.54 |

## Preliminary area estimates

Area estimates in km²:

| Class | 2021 | 2023 | 2025 |
|---|---:|---:|---:|
| Vegetation | 79.337 | 81.048 | 72.536 |
| Water | 71.572 | 87.698 | 84.728 |
| Built-up | 42.646 | 39.846 | 46.548 |
| Agriculture | 66.239 | 61.932 | 61.778 |
| Bare Land | 53.594 | 42.865 | 47.797 |

The common classified raster footprint is **313.389 km²**. This is the aligned analysis footprint, not necessarily the official administrative area of Maheshkhali.

### Estimated net change, 2021–2025

- Vegetation: −6.801 km²
- Water: +13.156 km²
- Built-up: +3.902 km²
- Agriculture: −4.460 km²
- Bare Land: −5.797 km²

These are preliminary model-based estimates, not independently verified environmental changes.

## Selected visual outputs

### Land-cover comparison
![Land-cover comparison, 2021–2025](app/assets/LandCover_Comparison_2021_2025.png)

### Estimated net change
![Estimated net change, 2021–2025](app/assets/LandCover_Net_Change_2021_2025.png)

### Land-cover transition analysis
![Land-cover transition heatmap, 2021–2025](app/assets/LandCover_Transition_Heatmap_2021_2025.png)

### Environmental change map
![Environmental change map, 2021–2025](app/assets/Maheshkhali_Environmental_Change_Map_2021_2025.png)

## Run the dashboard locally

Python 3.11 or later is recommended.

```bash
git clone https://github.com/wihisham/maheshkhali-environmental-intelligence.git
cd maheshkhali-environmental-intelligence
pip install -r requirements.txt
streamlit run app/app.py
```

## Repository structure

```text
app/
  app.py                 Streamlit dashboard
  requirements.txt       Dashboard dependencies
  assets/                Maps, figures and area data
data/                    Data-source and handling notes
docs/                    Research report and technical documentation
models/                  Model artifact documentation
notebooks/               Notebook workflow documentation
outputs/                 Output organization and documentation
```

Research materials are available in the repository: the [clean submission notebook](notebooks/Maheshkhali_Environmental_Intelligence_Submission.ipynb), [original working notebook](notebooks/Maheshkhali%20Environmental%20Intelligence.ipynb), [technical documentation](docs/TECHNICAL_DOCUMENTATION.md), and [research documentation index](docs/README.md). Large raw source datasets and private credentials are not included.

## Scientific limitations and interpretation

- Reference labels are from ESA WorldCover 2021, while the principal feature imagery includes 2025 observations.
- A model trained on 2025 features was applied to 2021 and 2023 imagery, introducing potential temporal domain shift.
- Random train-test splitting does not provide independent spatial validation; spatial autocorrelation may inflate apparent generalization.
- The five-class legend simplifies and remaps some source land-cover categories.
- Seasonal and tidal variability can affect spectral signatures.
- Independent field-based validation has not been conducted.

Accordingly, maps and area statistics should be interpreted as **preliminary model-based estimates**, not verified historical ground truth. Stronger conclusions require year-specific reference data, spatial cross-validation and independent accuracy assessment.

## References

1. Breiman, L. (2001). Random Forests. *Machine Learning*, 45, 5–32. https://doi.org/10.1023/A:1010933404324
2. Gorelick, N., et al. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*. https://doi.org/10.1016/j.rse.2017.06.031
3. ESA WorldCover (2021). https://esa-worldcover.org/
4. European Space Agency, Sentinel-2. https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-2

## License

MIT License. See [LICENSE](LICENSE).
