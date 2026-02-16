import plotly.graph_objects as go

from ui.layout.section import Section
from ui.layout.chart_card import ChartCard
from visualizations.sector import create_sector_rotation_chart


def create_sector_matrix_section(dashboard) -> Section:

    fig = create_sector_rotation_chart(
        dashboard.pipeline.composite_history,
        dashboard.pipeline.universe
    )

    return Section(
        title="Sector Rotation",
        description="Model sector positioning over time.",
        content=[
            ChartCard(
                go.FigureWidget(fig),
                dashboard=dashboard,
                card_id="peer.sector_rotation"
            )
        ]
    )
