from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Maheshkhali Environmental Intelligence",
    page_icon="🌍",
    layout="wide",
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

CLASSES = ["Vegetation", "Water", "Built-up", "Agriculture", "Bare Land"]
AREA = pd.DataFrame({
    "Land Cover": CLASSES,
    "2021": [79.337109, 71.572460, 42.646257, 66.238662, 53.594208],
    "2023": [81.047587, 87.697786, 39.846354, 61.932454, 42.864515],
    "2025": [72.536388, 84.728070, 46.548467, 61.778399, 47.797373],
})
CHANGE = pd.DataFrame({
    "Land Cover": CLASSES,
    "Net change (km²)": [-6.800721, 13.155610, 3.902210, -4.460264, -5.796835],
    "Net change (%)": [-8.571929, 18.380826, 9.150181, -6.733626, -10.816160],
})

st.title("Maheshkhali Environmental Intelligence")
st.caption(
    "Satellite-Based Machine Learning for Land Cover Classification and "
    "Environmental Change Detection in Maheshkhali Island, Bangladesh"
)
st.warning(
    "All maps and area statistics are preliminary model-based estimates. "
    "They are not independently verified historical ground truth."
)

page = st.sidebar.radio(
    "Explore",
    ["Overview", "Land Cover Analysis", "Environmental Change", "Maps", "Methodology", "About"],
)

if page == "Overview":
    st.header("Project Overview")
    st.write(
        "This project combines Sentinel-2 satellite imagery, Google Earth Engine, "
        "spectral indices and a Random Forest classifier to examine land-cover "
        "patterns for 2021, 2023 and 2025."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Observation years", "2021, 2023, 2025")
    c2.metric("Land-cover classes", "5")
    c3.metric("Overall test accuracy", "62.33%")
    st.caption("Common classified raster footprint: 313.389 km².")
    st.subheader("2025 land-cover area")
    latest = AREA[["Land Cover", "2025"]].rename(columns={"2025": "Area (km²)"})
    st.dataframe(latest, hide_index=True, use_container_width=True)

elif page == "Land Cover Analysis":
    st.header("Multi-Year Land-Cover Estimates")
    st.caption("Area in km² across the common classified raster footprint.")
    long_df = AREA.melt(id_vars="Land Cover", var_name="Year", value_name="Area (km²)")
    fig = px.bar(long_df, x="Land Cover", y="Area (km²)", color="Year", barmode="group")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(AREA.set_index("Land Cover").round(3), use_container_width=True)
    st.download_button(
        "Download area estimates (CSV)",
        AREA.to_csv(index=False).encode("utf-8"),
        file_name="landcover_area_2021_2023_2025.csv",
        mime="text/csv",
    )

elif page == "Environmental Change":
    st.header("Estimated Net Change: 2021–2025")
    fig = px.bar(CHANGE, x="Land Cover", y="Net change (km²)")
    fig.add_hline(y=0, line_dash="dash")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(CHANGE.round(3), hide_index=True, use_container_width=True)
    st.download_button(
        "Download net-change estimates (CSV)",
        CHANGE.to_csv(index=False).encode("utf-8"),
        file_name="landcover_net_change_2021_2025.csv",
        mime="text/csv",
    )
    st.info(
        "Area differences may reflect classification uncertainty, seasonal and "
        "tidal conditions, reference-label mismatch and temporal domain shift."
    )

elif page == "Maps":
    st.header("Research Maps and Figures")
    map_assets = [
        ("Maheshkhali_Environmental_Change_Map_2021_2025.png", "Environmental change map — 2021 to 2025"),
        ("LandCover_Comparison_2021_2025.png", "Land-cover comparison — 2021 to 2025"),
        ("LandCover_Net_Change_2021_2025.png", "Land-cover net change — 2021 to 2025"),
        ("LandCover_Transition_Heatmap_2021_2025.png", "Land-cover transition matrix — 2021 to 2025"),
    ]
    found = False
    for filename, title in map_assets:
        image_path = ASSETS / filename
        if image_path.exists():
            found = True
            st.subheader(title)
            st.image(str(image_path), use_container_width=True)
    if not found:
        st.info(
            "Map images have not yet been added to app/assets. "
            "See app/assets/README.md for the expected filenames."
        )

elif page == "Methodology":
    st.header("Research Methodology")
    st.markdown(
        """
        1. Delineate the Maheshkhali study area using administrative boundary data.
        2. Retrieve Sentinel-2 Surface Reflectance Harmonized imagery.
        3. Build seasonal composites for 1 January–1 May in 2021, 2023 and 2025.
        4. Mask clouds and shadows using the Scene Classification Layer.
        5. Extract B2, B3, B4, B8, NDVI and NDWI features.
        6. Derive simplified reference classes from ESA WorldCover 2021.
        7. Train and evaluate a Random Forest classifier.
        8. Apply the trained model to the three seasonal feature composites.
        9. Estimate class areas and construct a 2021–2025 transition matrix.
        """
    )
    st.write("Classifier: Random Forest, 300 estimators, balanced class weights, random state 42.")
    st.write("Reference labels: ESA WorldCover 2021.")
    st.write("Evaluation: stratified random 80/20 train-test split; 300 test samples.")

elif page == "About":
    st.header("About the Study")
    author_image = ASSETS / "IMG-20261201-WA0199~4.jpg"
    if author_image.exists():
        st.image(str(author_image), width=190, caption="Washiul Istiak Hisham")
    st.markdown(
        """
        **Author:** Washiul Istiak Hisham

        **Affiliation:** Department of Electrical and Electronic Engineering (EEE),
        Bangladesh University of Engineering and Technology (BUET), Dhaka, Bangladesh.
        """
    )
    st.markdown(
        "[GitHub repository](https://github.com/wihisham/maheshkhali-environmental-intelligence)"
    )
    st.subheader("Scientific limitations")
    st.markdown(
        """
        - Reference labels are based on ESA WorldCover 2021, while the principal
          feature imagery includes 2025 observations.
        - The 2025-trained model was applied to 2021 and 2023 imagery, introducing
          potential temporal domain shift.
        - Random train-test splitting does not provide independent spatial validation.
        - The five-class legend simplifies some source land-cover categories.
        - Seasonal and tidal variability may influence spectral characteristics.
        - Independent field-based validation has not been conducted.
        """
    )

with st.sidebar:
    st.divider()
    st.caption("Maheshkhali, Cox's Bazar, Bangladesh")
    st.caption("Preliminary research prototype")
