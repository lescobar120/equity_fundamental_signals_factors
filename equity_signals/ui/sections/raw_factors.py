import pandas as pd
import numpy as np
from ipywidgets import HTML

from ui.layout.section import Section
from ui.layout.chart_card import ChartCard
from ui.components import ProDesign


# -------------------------------------------------
# VALUE
# -------------------------------------------------

def create_value_section(dashboard) -> Section:

    ticker = dashboard.selected_ticker

    if ticker:
        stock = dashboard.data[dashboard.data['ticker'] == ticker].iloc[0]

        value_df = pd.DataFrame({
            "Factor": ["EV/EBITDA (inv)", "FCF Yield", "P/E (inv)"],
            "Z-Score": [
                stock["value_ev_ebitda"],
                stock["value_fcf_yield"],
                stock["value_pe"],
            ],
            "Weight": ["40%", "40%", "20%"]
        }).round(2)

        table_html = ProDesign.ranking_table(
            value_df,
            sortable=False,
            clickable=False
        )
    else:
        table_html = "<p style='color:#64748b;'>Select a stock to view raw factors.</p>"

    return Section(
        title="Value",
        content=[
            ChartCard(
                HTML(table_html),
                dashboard=dashboard,
                card_id="raw.value"
            )
        ]
    )


# -------------------------------------------------
# QUALITY
# -------------------------------------------------

def create_quality_section(dashboard) -> Section:

    ticker = dashboard.selected_ticker

    if ticker:
        stock = dashboard.data[dashboard.data['ticker'] == ticker].iloc[0]

        quality_df = pd.DataFrame({
            "Factor": ["ROIC", "ROIC Stability", "Margin", "Leverage (inv)", "Coverage"],
            "Z-Score": [
                stock["quality_roic"],
                stock["quality_stability"],
                stock["quality_margin"],
                stock["quality_leverage"],
                stock["quality_coverage"],
            ],
            "Weight": ["30%", "20%", "20%", "15%", "15%"]
        }).round(2)

        table_html = ProDesign.ranking_table(
            quality_df,
            sortable=False,
            clickable=False
        )
    else:
        table_html = "<p style='color:#64748b;'>Select a stock to view raw factors.</p>"

    return Section(
        title="Quality",
        content=[
            ChartCard(
                HTML(table_html),
                dashboard=dashboard,
                card_id="raw.quality"
            )
        ]
    )


# -------------------------------------------------
# MOMENTUM
# -------------------------------------------------

def create_momentum_section(dashboard) -> Section:

    ticker = dashboard.selected_ticker

    if ticker:
        stock = dashboard.data[dashboard.data['ticker'] == ticker].iloc[0]

        momentum_df = pd.DataFrame({
            "Factor": ["12-1mo Return", "6-1mo Return", "3-1mo Return"],
            "Raw Value": [
                stock.get("momentum_12_1", 0),
                stock.get("momentum_6_1", 0),
                stock.get("momentum_3_1", 0),
            ]
        }).round(4)

        momentum_df["Percentage"] = momentum_df["Raw Value"].apply(
            lambda x: f"{x:.2%}"
        )

        table_html = ProDesign.ranking_table(
            momentum_df,
            sortable=False,
            clickable=False
        )
    else:
        table_html = "<p style='color:#64748b;'>Select a stock to view raw factors.</p>"

    return Section(
        title="Momentum",
        content=[
            ChartCard(
                HTML(table_html),
                dashboard=dashboard,
                card_id="raw.momentum"
            )
        ]
    )

# -------------------------------------------------
# REVISION
# -------------------------------------------------

# def create_revision_section(dashboard) -> Section:

#     ticker = dashboard.selected_ticker

#     if ticker:
#         stock = dashboard.data[dashboard.data['ticker'] == ticker].iloc[0]

#         revision_df = pd.DataFrame({
#             "Factor": ["7d Breadth", "30d Breadth", "60d Breadth", "90d Breadth"],
#             "Value": [
#                 stock.get("eps_revision_7d", 0),
#                 stock.get("eps_revision_30d", 0),
#                 stock.get("eps_revision_60d", 0),
#                 stock.get("eps_revision_90d", 0),
#             ],
#             "Weight": ["10%", "40%", "30%", "20%"]
#         }).round(4)

#         # Format as percentage for readability
#         revision_df["Value"] = revision_df["Value"].apply(lambda x: f"{x:.2%}")

#         table_html = ProDesign.ranking_table(
#             revision_df,
#             sortable=False,
#             clickable=False
#         )
#     else:
#         table_html = "<p style='color:#64748b;'>Select a stock to view raw factors.</p>"

#     return Section(
#         title="Revision",
#         content=[
#             ChartCard(
#                 HTML(table_html),
#                 dashboard=dashboard,
#                 card_id="raw.revision"
#             )
#         ]
#     )

def create_revision_section(dashboard) -> Section:

    ticker = dashboard.selected_ticker

    if ticker:
        stock = dashboard.data[dashboard.data["ticker"] == ticker].iloc[0]

        rows = [
            ("Breadth 1W",  stock.get("breadth_1w",     np.nan), "10%"),
            ("Breadth 1M",  stock.get("breadth_1m",     np.nan), "25%"),
            ("Breadth 2M",  stock.get("breadth_2m",     np.nan), "15%"),
            ("Breadth 3M",  stock.get("breadth_3m",     np.nan), "10%"),
            ("EPS Chg 7D",  stock.get("eps_change_7d",  np.nan),  "5%"),
            ("EPS Chg 1M",  stock.get("eps_change_1m",  np.nan), "10%"),
            ("EPS Chg 2M",  stock.get("eps_change_2m",  np.nan), "10%"),
            ("EPS Chg 3M",  stock.get("eps_change_3m",  np.nan), "10%"),
            ("Dispersion",  stock.get("eps_dispersion", np.nan),  "5%"),
        ]

        revision_df = pd.DataFrame(rows, columns=["Factor", "Value", "Weight"])

        def fmt(val):
            if pd.isna(val):
                return "N/A"
            return f"{val:.1%}"

        revision_df["Value"] = revision_df["Value"].apply(fmt)

        table_html = ProDesign.ranking_table(revision_df, sortable=False, clickable=False)
    else:
        table_html = "<p style='color:#64748b;'>Select a stock to view raw factors.</p>"

    return Section(
        title="Revision",
        content=[
            ChartCard(
                HTML(table_html),
                dashboard=dashboard,
                card_id="raw.revision"
            )
        ]
    )

