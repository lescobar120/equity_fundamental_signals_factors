# ui/controls.py

import ipywidgets as widgets
from ipywidgets import VBox, HBox, HTML, Button, Dropdown, SelectMultiple, FloatSlider, Accordion

from ui.components import (
    Colors,
    ProDesign,
)


def create_controls_accordion(dashboard) -> Accordion:

    if dashboard.controller is None:
        raise RuntimeError(
            "Controller must be attached to dashboard BEFORE calling build()."
        )

    controller = dashboard.controller

    # ------------------------
    # Column 1: Stock selection
    # ------------------------

    col1_label = HTML(value=ProDesign.control_section_label("Stock Selection", "Select ticker"))

    dashboard.stock_selector = Dropdown(
        options=[""] + sorted(dashboard.data["ticker"].tolist()),
        value="",
        description="Ticker:",
        layout=widgets.Layout(width="220px"),
        style={"description_width": "50px"},
    )
    dashboard.stock_selector.observe(controller.on_stock_select, "value")

    col1 = VBox([col1_label, dashboard.stock_selector], layout=widgets.Layout(width="240px"))

    # ------------------------
    # Column 2: Composite factor selection
    # ------------------------

    col2_label = HTML(value=ProDesign.control_section_label("Chart Composite Factors", "Multi-select"))

    dashboard.factor_select = SelectMultiple(
        options=[
            "triage_score",
            "value_composite",
            "quality_composite",
            "momentum_composite",
            "weighted_divergence",
        ],
        value=["triage_score"],
        rows=5,
        layout=widgets.Layout(width="220px"),
    )
    dashboard.factor_select.observe(controller.on_factor_change, "value")

    col2 = VBox([col2_label, dashboard.factor_select], layout=widgets.Layout(width="240px"))

    # ------------------------
    # Column 3: Raw factor selection
    # ------------------------

    col3_label = HTML(value=ProDesign.control_section_label("Chart Raw Factors", "Individual signals"))

    dashboard.raw_factor_select = SelectMultiple(
        options=[
            "value_ev_ebitda",
            "value_fcf_yield",
            "value_pe",
            "quality_roic",
            "quality_stability",
            "quality_margin",
            "quality_leverage",
            "quality_coverage",
            "momentum_12_1",
            "momentum_6_1",
            "momentum_3_1",
        ],
        value=[],
        rows=5,
        layout=widgets.Layout(width="220px"),
    )
    dashboard.raw_factor_select.observe(controller.on_raw_factor_change, "value")

    col3 = VBox([col3_label, dashboard.raw_factor_select], layout=widgets.Layout(width="240px"))

    # ------------------------
    # Column 4: Peer comparison
    # ------------------------

    col4_label = HTML(value=ProDesign.control_section_label("Compare Stocks", "Select 2-5"))

    dashboard.comparison_select = SelectMultiple(
        options=sorted(dashboard.data["ticker"].tolist()),
        value=[],
        rows=5,
        layout=widgets.Layout(width="220px"),
    )
    dashboard.comparison_select.observe(controller.on_comparison_change, "value")

    col4 = VBox([col4_label, dashboard.comparison_select], layout=widgets.Layout(width="240px"))

    # ------------------------
    # Column 5: Weights
    # ------------------------

    col5_label = HTML(value=ProDesign.control_section_label("Factor Weights", "Adjust strategy"))

    dashboard.weight_value = FloatSlider(
        value=float(dashboard.weights.get("value", 0.25)),
        min=0,
        max=1,
        step=0.05,
        description="Value:",
        readout_format=".0%",
        layout=widgets.Layout(width="220px"),
        style={"description_width": "60px"},
    )

    dashboard.weight_quality = FloatSlider(
        value=float(dashboard.weights.get("quality", 0.25)),
        min=0,
        max=1,
        step=0.05,
        description="Quality:",
        readout_format=".0%",
        layout=widgets.Layout(width="220px"),
        style={"description_width": "60px"},
    )

    dashboard.weight_momentum = FloatSlider(
        value=float(dashboard.weights.get("momentum", 0.20)),
        min=0,
        max=1,
        step=0.05,
        description="Momentum:",
        readout_format=".0%",
        layout=widgets.Layout(width="220px"),
        style={"description_width": "60px"},
    )

    dashboard.recalc_btn = Button(
        description="Recalculate Scores",
        button_style="primary",
        layout=widgets.Layout(width="220px", margin="12px 0 0 0"),
    )
    dashboard.recalc_btn.on_click(controller.on_recalculate_click)

    col5 = VBox(
        [
            col5_label,
            dashboard.weight_value,
            dashboard.weight_quality,
            dashboard.weight_momentum,
            dashboard.recalc_btn,
        ],
        layout=widgets.Layout(width="240px"),
    )

    controls_box = HBox(
        [col1, col2, col3, col4, col5],
        layout=widgets.Layout(
            gap="20px",
            padding="24px",
            background_color=Colors.BG_CARD,
            border=f"1px solid {Colors.BORDER}",
        ),
    )

    accordion = Accordion(children=[controls_box])
    accordion.set_title(0, "Controls & Settings - Click to Expand")
    accordion.selected_index = None

    return accordion
