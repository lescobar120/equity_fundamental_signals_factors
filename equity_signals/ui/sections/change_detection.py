import pandas as pd
from ipywidgets import HTML

from ui.layout.section import Section
from ui.layout.chart_card import ChartCard
from ui.components import Colors, ProDesign


def _build_table(df, message):
    return ProDesign.ranking_table(
        df if len(df) > 0 else pd.DataFrame({"Message": [message]}),
        sortable=True,
        clickable=False
    )

def create_large_upgrades_section(dashboard):

    cols = [
        "ticker",
        "sector",
        "triage_decile",
        "decile_change",
        "score_change",
        "value_composite",
        "quality_composite",
        "momentum_composite",
        "revision_composite",
    ]
    
    df = dashboard.changes
    upgrades = df[df["large_upgrade"]].nlargest(10, "score_change")[cols].round(2)
    upgrades["decile_change"] = abs(upgrades["decile_change"])
    
    return Section(
        title="Large Upgrades",
        description="Stocks moving 3+ deciles upward.",
        title_color=Colors.POSITIVE,
        content=[
            ChartCard(
                HTML(value=_build_table(upgrades, "No large upgrades")),
                height="expanded",
                dashboard=dashboard,
                card_id="changes.upgrades"
            )
        ]
    )


def create_large_downgrades_section(dashboard):

    cols = [
        "ticker",
        "sector",
        "triage_decile",
        "decile_change",
        "score_change",
        "value_composite",
        "quality_composite",
        "momentum_composite",
        "revision_composite",
    ]
    
    df = dashboard.changes
    downgrades = df[df["large_downgrade"]].nsmallest(10, "score_change")[cols].round(2)

    return Section(
        title="Large Downgrades",
        description="Stocks moving 3+ deciles downward.",
        title_color=Colors.NEGATIVE,
        content=[
            ChartCard(
                HTML(value=_build_table(downgrades, "No large downgrades")),
                height="expanded",
                dashboard=dashboard,
                card_id="changes.downgrades"
            )
        ]
    )


def create_new_top_section(dashboard):
    
    cols = [
        "ticker",
        "sector",
        "triage_score",
        "triage_decile",
        "value_composite",
        "quality_composite",
        "momentum_composite",
        "revision_composite",
    ]
    
    df = dashboard.changes
    new_top = df[df["new_top_tier"]][cols].round(2)

    return Section(
        title="New Top Tier Entrants",
        description="Stocks newly entering Deciles 1–2.",
        title_color=Colors.HIGHLIGHT,
        content=[
            ChartCard(
                HTML(value=_build_table(new_top, "No new entrants")),
                height="expanded",
                dashboard=dashboard,
                card_id="changes.new_top"
            )
        ]
    )

