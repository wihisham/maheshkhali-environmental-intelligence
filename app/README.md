# Streamlit dashboard

The dashboard provides an interactive overview of the multi-year land-cover estimates and environmental change analysis.

## Run locally

From the repository root, install the dependencies:

```bash
pip install -r requirements.txt
```

Then launch the app:

```bash
streamlit run app/app.py
```

## Optional figures

Place the following PNG files in the `app/assets/` directory to display them on the Environmental Change page:

- `Maheshkhali_Environmental_Change_Map_2021_2025.png`
- `LandCover_Comparison_2021_2025.png`
- `LandCover_Net_Change_2021_2025.png`
- `LandCover_Transition_Heatmap_2021_2025.png`

The dashboard remains usable without these optional images. It currently includes the multi-year area and net-change values documented in the research workflow.

## Interpretation

All values are preliminary model-based estimates. The model was trained using 2025 image features and simplified labels derived from ESA WorldCover 2021, then applied to 2021, 2023, and 2025 imagery. Temporal domain shift, reference-label mismatch, seasonal/tidal variation, and the lack of independent spatial validation limit interpretation. Do not present these estimates as independently validated historical ground truth.
