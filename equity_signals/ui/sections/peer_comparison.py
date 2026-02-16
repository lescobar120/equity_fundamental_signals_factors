import plotly.graph_objects as go

from ui.layout.section import Section
from ui.layout.chart_card import ChartCard
from visualizations.peer_comparison import create_peer_comparison


def create_peer_comp_section(dashboard) -> Section:

    return Section(
        title="Peer Analysis",
        content=[
            ChartCard(
                go.FigureWidget(
                    create_peer_comparison(
                        dashboard.data,
                        dashboard.comparison_tickers
                    )
                ),
                dashboard=dashboard,
                card_id="peer.comparison"
            )
        ]
    )
