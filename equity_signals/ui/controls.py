# ui/controls.py - REFACTORED

import ipywidgets as widgets
from ipywidgets import VBox, HBox, HTML, Button, Dropdown, SelectMultiple, FloatSlider, Accordion

from ui.components import Colors, ProDesign

import asyncio
from visualizations.stock_analysis import create_factor_history_chart, animate_factor_history_async

# ============================================================================
# CONSTANTS - Control dimensions for consistency
# ============================================================================

WIDGET_WIDTH = "180px"
WIDGET_WIDTH_WIDE = "260px"
COLUMN_WIDTH = "240px"
GAP = "8px"
GAP_LARGE = "12px"
GAP_XL = "24px"
SLIDER_DESC_WIDTH = "80px"  # Increased from 60px - prevents label cutoff
MULTI_SELECT_ROWS = 6  # Increased from 5 for better visibility


import IPython.display as idisp

idisp.display(idisp.HTML("""
<style>
.widget-button.normalize-btn {
    background-color: transparent !important;
    border: 1px solid #2d3748 !important;
    color: #94a3b8 !important;
}
.widget-button.normalize-btn:hover {
    border-color: #94a3b8 !important;
    color: #e2e8f0 !important;
}
</style>
"""))


# Helper functions
def _format_validation_warning(total_weight: float) -> str:
    """Format validation warning when weights don't sum to 100%"""
    from ui.components import Colors
    
    if total_weight > 1.0:
        message = f"⚠️ Weights sum to {total_weight:.0%} (over 100%)"
    else:
        message = f"⚠️ Weights sum to {total_weight:.0%} (under 100%)"
    
    return f"""
    <div style='
        font-size: 11px; 
        color: {Colors.WARNING}; 
        padding: 8px 12px;
        background: rgba(245, 158, 11, 0.1);
        border-left: 2px solid {Colors.WARNING};
        margin-top: 4px;
    '>
        {message}
    </div>
    """
    
# ============================================================================
# MAIN FUNCTION
# ============================================================================

def create_controls_accordion(dashboard) -> Accordion:
    """
    Create controls panel with improved spacing and readability
    
    Improvements:
    - Wider widgets (260px vs 220px)
    - Larger slider description width (80px vs 60px) - prevents cutoff
    - More vertical spacing between elements
    - Better visual hierarchy with consistent gaps
    """
    
    if dashboard.controller is None:
        raise RuntimeError(
            "Controller must be attached to dashboard BEFORE calling build()."
        )

    controller = dashboard.controller

    # ------------------------
    # Column 1: Stock Selection
    # ------------------------
    
    col1 = _create_stock_selection_column(dashboard, controller)

    # ------------------------
    # Column 2: Composite Factors
    # ------------------------
    
    col2 = _create_composite_factors_column(dashboard, controller)

    # ------------------------
    # Column 3: Raw Factors
    # ------------------------
    
    col3 = _create_raw_factors_column(dashboard, controller)

    # ------------------------
    # Column 4: Peer Comparison
    # ------------------------
    
    col4 = _create_peer_comparison_column(dashboard, controller)

    # ------------------------
    # Column 5: Factor Weights
    # ------------------------
    
    col5 = _create_factor_weights_column(dashboard, controller)

    # ------------------------
    # Assemble
    # ------------------------
    
    controls_box = HBox(
        [col1, col2, col3, col4, col5],
        layout=widgets.Layout(
            gap=GAP_XL,
            padding="28px",
            background_color=Colors.BG_CARD,
            border=f"1px solid {Colors.BORDER}",
        ),
    )

    accordion = Accordion(children=[controls_box])
    accordion.set_title(0, "Controls & Settings - Click to Expand")
    accordion.selected_index = None

    return accordion


# ============================================================================
# COLUMN BUILDERS - Extracted for clarity
# ============================================================================

def _create_stock_selection_column(dashboard, controller) -> VBox:
    """Stock selection dropdown"""
    
    label = HTML(
        value=ProDesign.control_section_label(
            "Stock Selection", 
            "Select ticker to view analysis"
        )
    )

    dashboard.stock_selector = Dropdown(
        options=[""] + sorted(dashboard.data["ticker"].tolist()),
        value="",
        description="Ticker:",
        layout=widgets.Layout(width=WIDGET_WIDTH),
        style={"description_width": "initial"},
    )
    dashboard.stock_selector.observe(controller.on_stock_select, "value")

    return VBox(
        [label, dashboard.stock_selector], 
        layout=widgets.Layout(
            #align_items="center",
            width=COLUMN_WIDTH,
            gap=GAP  # Vertical spacing between label and widget
        )
    )


def _create_composite_factors_column(dashboard, controller) -> VBox:
    """Composite factor multi-select for charting"""
    
    label = HTML(
        value=ProDesign.control_section_label(
            "Chart Composite Factors", 
            "Multi-select to overlay on time series"
        )
    )

    dashboard.factor_select = SelectMultiple(
        options=[
            "triage_score",
            "value_composite",
            "quality_composite",
            "momentum_composite",
            "weighted_divergence",
        ],
        value=["triage_score"],
        rows=MULTI_SELECT_ROWS,
        layout=widgets.Layout(width=WIDGET_WIDTH),
    )
    dashboard.factor_select.observe(controller.on_factor_change, "value")

    return VBox(
        [label, dashboard.factor_select], 
        layout=widgets.Layout(
            width=COLUMN_WIDTH,
            gap=GAP
        )
    )


def _create_raw_factors_column(dashboard, controller) -> VBox:
    """Raw factor multi-select for charting"""
    
    label = HTML(
        value=ProDesign.control_section_label(
            "Chart Raw Factors", 
            "Individual signal time series"
        )
    )

    dashboard.raw_factor_select = SelectMultiple(
        options=[
            # value
            "value_ev_ebitda",
            "value_fcf_yield",
            "value_pe",
            # quality
            "quality_roic",
            "quality_stability",
            "quality_margin",
            "quality_leverage",
            "quality_coverage",
            # momentum
            "momentum_12_1",
            "momentum_6_1",
            "momentum_3_1",
            # revision breadth
            "breadth_1w",
            "breadth_1m",
            "breadth_2m",
            "breadth_3m",
            # revision eps changes
            "eps_change_7d",
            "eps_change_1m",
            "eps_change_2m",
            "eps_change_3m",
            # revision dispersion
            "eps_dispersion",
        ],
        value=[],
        rows=MULTI_SELECT_ROWS,
        layout=widgets.Layout(width=WIDGET_WIDTH),
    )
    dashboard.raw_factor_select.observe(controller.on_raw_factor_change, "value")

    return VBox(
        [label, dashboard.raw_factor_select], 
        layout=widgets.Layout(
            width=COLUMN_WIDTH,
            gap=GAP
        )
    )


def _create_peer_comparison_column(dashboard, controller) -> VBox:
    """Peer comparison multi-select"""
    
    label = HTML(
        value=ProDesign.control_section_label(
            "Compare Stocks", 
            "Select 2-5 stocks for side-by-side analysis"
        )
    )

    dashboard.comparison_select = SelectMultiple(
        options=sorted(dashboard.data["ticker"].tolist()),
        value=[],
        rows=MULTI_SELECT_ROWS,
        layout=widgets.Layout(width=WIDGET_WIDTH),
    )
    dashboard.comparison_select.observe(controller.on_comparison_change, "value")

    return VBox(
        [label, dashboard.comparison_select], 
        layout=widgets.Layout(
            width=COLUMN_WIDTH,
            gap=GAP
        )
    )


def _create_factor_weights_column(dashboard, controller) -> VBox:
    """
    Factor weight sliders with validation
    
    All 4 factors are now sliders.
    Warning appears if total ≠ 100%.
    """
    
    label = HTML(
        value=ProDesign.control_section_label(
            "Factor Weights", 
            "Adjust strategy allocation (must sum to 100%)"
        )
    )

    # Value slider
    dashboard.weight_value = FloatSlider(
        value=float(dashboard.weights.get("value", 0.25)),
        min=0,
        max=1,
        step=0.05,
        description="Value:",
        readout_format=".0%",
        layout=widgets.Layout(width=WIDGET_WIDTH_WIDE),
        style={"description_width": SLIDER_DESC_WIDTH},
    )

    # Quality slider
    dashboard.weight_quality = FloatSlider(
        value=float(dashboard.weights.get("quality", 0.25)),
        min=0,
        max=1,
        step=0.05,
        description="Quality:",
        readout_format=".0%",
        layout=widgets.Layout(width=WIDGET_WIDTH_WIDE),
        style={"description_width": SLIDER_DESC_WIDTH},
    )

    # Momentum slider
    dashboard.weight_momentum = FloatSlider(
        value=float(dashboard.weights.get("momentum", 0.20)),
        min=0,
        max=1,
        step=0.05,
        description="Momentum:",
        readout_format=".0%",
        layout=widgets.Layout(width=WIDGET_WIDTH_WIDE),
        style={"description_width": SLIDER_DESC_WIDTH},
    )

    # Revision slider (NEW - no longer auto-calculated)
    dashboard.weight_revision = FloatSlider(
        value=float(dashboard.weights.get("revision", 0.20)),
        min=0,
        max=1,
        step=0.05,
        description="Revision:",
        readout_format=".0%",
        layout=widgets.Layout(width=WIDGET_WIDTH_WIDE),
        style={"description_width": SLIDER_DESC_WIDTH},
    )

    dashboard.normalize_btn = Button(
        description="Normalize to 100%",
        button_style="", 
        layout=widgets.Layout(
            width=WIDGET_WIDTH_WIDE,
            height="26px",  # Smaller than recalculate
            margin="4px 0",
        ),
        tooltip="Adjust all weights proportionally to sum to 100%"
    )
    dashboard.normalize_btn.add_class('normalize-btn')
    
    def normalize_weights(_):
        total = (
            dashboard.weight_value.value + 
            dashboard.weight_quality.value + 
            dashboard.weight_momentum.value +
            dashboard.weight_revision.value
        )
        
        if total > 0:  # Avoid division by zero
            dashboard.weight_value.value = dashboard.weight_value.value / total
            dashboard.weight_quality.value = dashboard.weight_quality.value / total
            dashboard.weight_momentum.value = dashboard.weight_momentum.value / total
            dashboard.weight_revision.value = dashboard.weight_revision.value / total
    
    dashboard.normalize_btn.on_click(normalize_weights)

    # Validation warning (shows when weights don't sum to 100%)
    dashboard.weight_validation = HTML(value="")

    # Update validation when any slider changes
    def update_validation(_):
        total = (
            dashboard.weight_value.value + 
            dashboard.weight_quality.value + 
            dashboard.weight_momentum.value +
            dashboard.weight_revision.value
        )
        
        # Show warning if not ~100%
        if abs(total - 1.0) > 0.01:  # 1% tolerance for floating point
            dashboard.weight_validation.value = _format_validation_warning(total)
        else:
            dashboard.weight_validation.value = ""
    
    # Attach to all 4 sliders
    dashboard.weight_value.observe(update_validation, 'value')
    dashboard.weight_quality.observe(update_validation, 'value')
    dashboard.weight_momentum.observe(update_validation, 'value')
    dashboard.weight_revision.observe(update_validation, 'value')

    # Recalculate button
    dashboard.recalc_btn = Button(
        description="Recalculate Scores",
        button_style="primary",
        layout=widgets.Layout(
            width=WIDGET_WIDTH_WIDE, 
            margin="8px 0 0 0",
            height="36px"
        ),
    )
    dashboard.recalc_btn.on_click(controller.on_recalculate_click)

    return VBox(
        [
            label,
            dashboard.weight_value,
            dashboard.weight_quality,
            dashboard.weight_momentum,
            dashboard.weight_revision,
            dashboard.normalize_btn,
            dashboard.weight_validation,
            dashboard.recalc_btn,
        ],
        layout=widgets.Layout(
            #width=COLUMN_WIDTH,
            gap=GAP_LARGE
        ),
    )




