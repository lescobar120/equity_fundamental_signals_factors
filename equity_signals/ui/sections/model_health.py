import plotly.graph_objects as go

from ui.layout.chart_card import ChartCard
from ui.layout.section import Section
from ui.layout.stack import HStack

from visualizations.signal_quality import create_signal_quality_panel
from visualizations.factor_timing import create_factor_timing_chart


def create_model_health_section(dashboard):

    return Section(
        title="Model Health",
        description="Signal diagnostics and factor performance.",
        content=[
            HStack([
                ChartCard(
                    create_signal_quality_panel(dashboard.signal_quality),
                    height="xl",
                    dashboard=dashboard,
                    card_id="overview.signal_quality"
                ),
                ChartCard(
                    go.FigureWidget(
                        create_factor_timing_chart(dashboard.signal_quality)
                    ),
                    show_plotly_title=True,
                    dashboard=dashboard,
                    card_id="overview.factor_timing"
                )
            ], widths=["60%", "40%"])
        ]
    )
