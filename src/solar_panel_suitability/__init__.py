"""
Solar Panel Suitability Mapping
A geospatial analysis toolkit for identifying optimal rooftops for solar panel installation.

Usage:
    import solar_panel_suitability as sps
    buildings = sps.fetch_pdok_buildings((4.89, 52.37, 4.90, 52.375))
"""

__version__ = "0.1.2"
__author__ = "Mo Anwar"
__license__ = "MIT"
__email__ = "mohammadanwarx99@gmail.com"

# Re-export the public API so everything is reachable as sps.<name>.
# The REST API (solar_panel_suitability.api) is not imported here: it loads data on import.
from .data_acquisition import fetch_pdok_buildings, PVGISPVCalcClient
from .geometry import (
    calculate_roof_area,
    calculate_roof_orientation,
    calculate_roof_slope,
    get_roof_vertices,
    load_solar_data,
    interpolate_solar_at_point,
    interpolate_solar_at_buildings,
    BuildingGeometryProcessor,
)
from .solar import calculate_solar_potential, calculate_roi, calculate_payback_period
from .shading import calculate_shading_factor, find_nearby_buildings, calculate_shadow_length
from .spatial_search import SpatialIndex, binary_search_building_by_score, find_top_k_buildings
from .ranking import (
    calculate_suitability_score,
    classify_building_suitability,
    rank_buildings,
    get_priority_list,
)
from .visualization import (
    plot_solar_potential_choropleth,
    create_interactive_folium_map,
    plot_pairwise_analysis,
    create_top_buildings_map,
    plot_suitability_map,
    plot_solar_irradiance_map,
    plot_categorical_map,
    plot_suitability_distribution,
    plot_top_buildings,
    plot_scatter_analysis,
    generate_summary_report,
    create_visualization_suite,
)
from .utils import (
    setup_logging,
    validate_geometry,
    transform_crs,
    save_geojson,
    load_geojson,
    load_config,
    format_area,
    format_energy,
)
