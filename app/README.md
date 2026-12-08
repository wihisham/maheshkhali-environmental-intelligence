# Streamlit Dashboard

Interactive dashboard for exploring the preliminary land-cover estimates and model-based environmental change analysis.

## Run locally

From the repository root:

```bash
python -m pip install -r requirements.txt
streamlit run app/app.py
```

## Dashboard sections

- **Overview:** study summary, observation years, class count and reported test accuracy.
- **Land Cover Analysis:** class-area comparisons for 2021, 2023 and 2025, with CSV download.
- **Environmental Change:** estimated 2021–2025 net change, with CSV download.
- **Maps:** displays optional WebP images from `app/assets/`.
- **Methodology:** summary of the remote-sensing and machine-learning workflow.
- **About:** author, affiliation and scientific limitations.

## Optional map assets

Place the following files in `app/assets/` to display them in the Maps section:

- `Maheshkhali_LandCover_Map_2025.webp`
- `Maheshkhali_Environmental_Change_Map_2021_2025.webp`
- `LandCover_Area_Comparison_2025.webp`
- `LandCover_Composition_2025.webp`

The app remains usable without these optional image files because its charts are generated from the area estimates embedded in `app/app.py`.

## Interpretation

All values are preliminary model-based estimates. The model uses simplified ESA WorldCover 2021 reference labels, is trained on 2025 features and is applied to 2021, 2023 and 2025 imagery. Temporal domain shift, reference-label mismatch, seasonal/tidal variation and the lack of independent spatial validation limit interpretation. Do not present these estimates as independently validated historical ground truth.

## Deployment

The app can be deployed through Streamlit Community Cloud by selecting this repository, setting the app entry point to `app/app.py`, and using `requirements.txt` for dependencies. Deployment requires the repository owner's explicit setup in Streamlit Community Cloud.
