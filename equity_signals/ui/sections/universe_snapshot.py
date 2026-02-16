import plotly.graph_objects as go

from ui.layout.chart_card import ChartCard
from ui.layout.section import Section
from ui.layout.stack import HStack

from ui.dashboard_components.stock_table import build_top_stocks_table
from visualizations.distributions import create_decile_distribution


def create_universe_snapshot_section(dashboard):

    stock_table = build_top_stocks_table(
        dashboard.data,
        selected_ticker=dashboard.selected_ticker,
        on_export=dashboard.controller.on_export
    )

    return Section(
        title="Universe Snapshot",
        description="Cross-sectional rankings and distribution.",
        content=[
            HStack([
                ChartCard(
                    stock_table,
                    height="xl",
                    dashboard=dashboard,
                    card_id="overview.top_stocks"
                ),
                ChartCard(
                    go.FigureWidget(
                        create_decile_distribution(dashboard.data)
                    ),
                    show_plotly_title=True,
                    dashboard=dashboard,
                    card_id="overview.deciles"
                )
            ], widths=["60%", "40%"])
        ]
    )
