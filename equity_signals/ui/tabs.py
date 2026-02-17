
import pandas as pd
import plotly.graph_objects as go
import ipywidgets as widgets
from ipywidgets import VBox, HBox, HTML, Button, Dropdown, IntRangeSlider, SelectMultiple, FloatSlider, Tab, Accordion, Text

from ui.components import (
    Colors, # CONSISTENT COLOR SYSTEM
    ProDesign # DESIGN COMPONENTS
)

from visualizations.signal_quality import create_signal_quality_panel
# from visualizations.change_detection import create_change_detection_table
from visualizations.stock_analysis import (
    create_estimate_revision_chart,
    create_returns_comparison,
    create_alpha_chart,
    create_factor_waterfall
)
from visualizations.distributions import create_decile_distribution
from visualizations.factor_timing import create_factor_timing_chart
from visualizations.peer_comparison import create_peer_comparison
from visualizations.sector import create_sector_rotation_chart

#from application.equity_dashboard_pro import ProfessionalDashboard
from ui.sections.model_health import create_model_health_section
from ui.sections.universe_snapshot import create_universe_snapshot_section

from ui.layout.section import Section

from ui.sections.stock.decision_attribution import create_decision_attribution_section
from ui.sections.stock.performance_context import create_performance_context_section
from ui.sections.stock.fundamentals import create_fundamentals_section
from ui.sections.stock.raw_signal_diagnostics import create_raw_signal_section

from ui.sections.change_detection import (
    create_large_upgrades_section,
    create_large_downgrades_section,
    create_new_top_section
)

from ui.sections.raw_factors import (
    create_value_section,
    create_quality_section,
    create_momentum_section,
    create_revision_section,
)

from ui.sections.peer_comparison import create_peer_comp_section
from ui.sections.sector_matrix import create_sector_matrix_section



def create_overview_tab(
    dashboard#: ProfessionalDashboard
) -> Section:

    # ----- MODEL HEALTH -----
    model_health = create_model_health_section(dashboard)

    # ----- UNIVERSE SNAPSHOT -----
    universe_snapshot = create_universe_snapshot_section(dashboard)
    
    return Section(
        title="Overview",
        content=[
            model_health,
            universe_snapshot
        ]
    )


def create_change_detection_tab(
    dashboard#: ProfessionalDashboard
) -> Section:

    return Section(
        title="Change Detection",
        description="Significant ranking moves vs previous period.",
        content=[
            create_large_upgrades_section(dashboard),
            create_large_downgrades_section(dashboard),
            create_new_top_section(dashboard)
        ]
    )


def create_stock_tab(
    dashboard#: ProfessionalDashboard
) -> Section:

    return Section(
        title="Stock Analysis",
        content=[
            create_decision_attribution_section(dashboard),
            create_performance_context_section(dashboard),
            create_fundamentals_section(dashboard),
            create_raw_signal_section(dashboard)
        ]
    )


def create_raw_factors_tab(dashboard) -> Section:
    
    ticker = dashboard.selected_ticker or ''
    
    return Section(
        title=f"{ticker} - Raw Factors",
        content=[
            create_value_section(dashboard),
            create_quality_section(dashboard),
            create_momentum_section(dashboard),
            create_revision_section(dashboard),
        ]
    )



def create_peer_comparison_tab(dashboard) -> Section:

    info = HTML(
        ProDesign.explainer_box(
            "Peer Comparison: Select 2–5 stocks in controls. "
            "Sector Heatmap: Average factor scores by sector."
        )
    )

    return Section(
        title="Peer Comparison",
        content=[
            info,
            create_peer_comp_section(dashboard),
            create_sector_matrix_section(dashboard)
        ]
    )

