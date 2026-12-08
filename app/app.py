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

CLASS_ORDER = ["Vegetation", "Water", "Built-up", "Agriculture", "Bare Land"]
AREA_DATA = pd.DataFrame(
    {
        "Land Cover": CLASS_ORDER,
        "2021": [79.337109, 71.572460, 42.646257, 66.238662, 53.594208],
        "2023": [81.047587, 87.697786, 39.846354, 61.932454, 42.864515],
        "2025": [72.536388, 84.728070, 46.548467, 61.778399, 47.797373],
    }
)

st.title("Maheshkhali Environmental Intelligence")
st.caption(
    "Satellite-based machine learning for land-cover classification "
    "and environmental change detection in Maheshkhali Island, Bangladesh"
)

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Explore",
    ["Overview", "Land Cover Analysis", "Environmental Change", "Methodology", "About"],
)

if page == "Overview":
    st.header("Project Overview")
    st.write(
        "This research explores the use of Sentinel-2 satellite imagery, "
        "spectral indices, and a Random Forest classifier to map land cover "
        "and examine model-based changes across 2021, 2023, and 2025."
    )
    a, b, c = st.columns(3)
    a.metric("Observation years", "2021, 2023, 2025")
    b.metric("Land-cover classes", "5")
    c.metric("Test accuracy", "62.33%")
    st.info(
        "The reported results are preliminary model-based estimates. "
        "They are not independently validated ground truth."
    )

elif page == "Land Cover Analysis":
    st.header("Multi-Year Land-Cover Estimates")
    st.caption("Area in km²; common classified raster footprint: 313.389 km².")
    long_df = AREA_DATA.melt(
        id_vars="Land Cover", var_name="Year", value_name="Area (km²)"
    )
    fig = px.bar(
        long_df,
        x="Land Cover",
        y="Area (km²)",
        color="Year",
        barmode="group",
        title="Estimated land-cover area by year",
    )
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(AREA_DATA.set_index("Land Cover").round(3), use_container_width=True)

elif page == "Environmental Change":
    st.header("Estimated Net Change: 2021–2025")
    changes = pd.DataFrame(
        {
            "Land Cover": CLASS_ORDER,
            "Net change (km²)": [
                -6.800721,
                13.155610,
                3.902210,
                -4.460264,
                -5.796835,
            ],
        }
    )
    fig = px.bar(
        changes,
        x="Land Cover",
        y="Net change (km²)",
        title="Model-estimated net land-cover change",
    )
    fig.add_hline(y=0, line_dash="dash")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(changes.round(3), use_container_width=True)
    st.warning(
        "Changes may reflect classification uncertainty, seasonal/tidal "
        "conditions, reference-label mismatch, and temporal domain shift. "
        "Do not interpret them as confirmed causes or field-verified change."
    )
    for filename, caption in [
        ("Maheshkhali_Environmental_Change_Map_2021_2025.png", "Environmental change map"),
        ("LandCover_Comparison_2021_2025.png", "Land-cover comparison"),
        ("LandCover_Net_Change_2021_2025.png", "Net-change figure"),
        ("LandCover_Transition_Heatmap_2021_2025.png", "Transition matrix heatmap"),
    ]:
        image_path = ASSETS / filename
        if image_path.exists():
            st.subheader(caption)
            st.image(str(image_path), use_container_width=True)

elif page == "Methodology":
    st.header("Research Methodology")
    st.markdown(
        """
        1. Delineate the Maheshkhali study area.
        2. Retrieve Sentinel-2 Surface Reflectance Harmonized imagery.
        3. Build seasonal composites for 1 January–1 May in 2021, 2023, and 2025.
        4. Mask clouds and shadows using the Scene Classification Layer.
        5. Extract B2, B3, B4, B8, NDVI, and NDWI features.
        6. Derive simplified reference classes from ESA WorldCover 2021.
        7. Train a Random Forest classifier and evaluate a stratified random holdout.
        8. Apply the trained classifier to the three seasonal feature composites.
        9. Estimate class areas and construct a 2021–2025 transition matrix.
        """
    )
    st.write("Model: Random Forest; 300 estimators; balanced class weights; random state 42.")
    st.write("Reference-label source: ESA WorldCover 2021.")

elif page == "About":
    st.header("About the Study")
    st.markdown(
        """
        **Author:** Washiul Istiak Hisham

        **Affiliation:** Department of Electrical and Electronic Engineering (EEE),
        Bangladesh University of Engineering and Technology (BUET), Dhaka, Bangladesh.

        **Research focus:** Satellite remote sensing, machine learning, land-cover
        classification, and environmental change analysis.
        """
    )
    st.markdown(
        "[Source code and documentation](https://github.com/wihisham/maheshkhali-environmental-intelligence)"
    )

with st.sidebar:
    st.divider()
    st.caption("Maheshkhali Environmental Intelligence")
    st.caption("Preliminary research prototype")
