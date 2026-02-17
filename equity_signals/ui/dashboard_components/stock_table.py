import ipywidgets as widgets
from ui.components import Colors, ProDesign


def build_top_stocks_table(
    data,
    selected_ticker=None,
    on_export=None,
):
    """
    Pure UI component.
    No dashboard dependency.
    No self usage.
    """

    top_stocks = data.nlargest(20, "triage_score")[[
        "ticker",
        "sector",
        "triage_score",
        "triage_decile",
        "value_composite",
        "quality_composite",
        "momentum_composite",
        "revision_composite",
    ]].round(3)

    header = widgets.HTML(
        value=ProDesign.section_header(
            "Top Ranked Stocks",
            "Select a stock in the Stock Analysis tab."
        )
    )

    grid_cols = "120px 90px 110px 70px 70px 70px 70px 70px 90px"

    table_header_html = f"""
    <div style="
        display: grid;
        grid-template-columns: {grid_cols};
        gap: 8px;
        padding: 10px 8px;
        background: {Colors.BG_DARK};
        border-bottom: 2px solid {Colors.BORDER_LIGHT};
        font-weight: 600;
        color: {Colors.TEXT_SECONDARY};
        font-size: 10px;
        letter-spacing: 0.06em;
        text-transform: uppercase;
    ">
        <div>ACTION</div>
        <div>TICKER</div>
        <div>SECTOR</div>
        <div style="text-align:right;">SCORE</div>
        <div style="text-align:right;">DECILE</div>
        <div style="text-align:right;">VALUE</div>
        <div style="text-align:right;">QUALITY</div>
        <div style="text-align:right;">MOMENTUM</div>
        <div style="text-align:right;">REVISION</div>
    </div>
    """

    row_html_blocks = []

    for _, row in top_stocks.iterrows():
        ticker = row["ticker"]
        is_selected = (ticker == selected_ticker)

        bg = "rgba(59, 130, 246, 0.15)" if is_selected else Colors.BG_CARD
        score_color = Colors.get_performance_color(row["triage_score"])
        value_color = Colors.get_performance_color(row["value_composite"])
        quality_color = Colors.get_performance_color(row["quality_composite"])
        momentum_color = Colors.get_performance_color(row["momentum_composite"])
        revision_color = Colors.get_performance_color(row["revision_composite"])

        decile = int(row["triage_decile"])
        decile_color = (
            Colors.POSITIVE if decile <= 2 else
            Colors.NEGATIVE if decile >= 9 else
            Colors.TEXT_PRIMARY
        )

        action_cell = f"""
        <div style="
            color: #3b82f6;
            font-weight: 600;
        ">
            View {ticker}
        </div>
        """

        row_html = f"""
        <div style="
            display: grid;
            grid-template-columns: {grid_cols};
            gap: 8px;
            padding: 10px 8px;
            background: {bg};
            border-bottom: 1px solid {Colors.BORDER};
            font-family: 'SF Mono', Monaco, monospace;
            font-size: 12px;
            align-items: center;
        ">
            {action_cell}
            <div style="color:{Colors.TEXT_PRIMARY}; font-weight:700;">{ticker}</div>
            <div style="color:{Colors.TEXT_SECONDARY}; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">
                {str(row["sector"])[:24]}
            </div>
            <div style="color:{score_color}; text-align:right;">{row["triage_score"]:.2f}</div>
            <div style="color:{decile_color}; text-align:right;">{decile}</div>
            <div style="color:{value_color}; text-align:right;">{row["value_composite"]:.2f}</div>
            <div style="color:{quality_color}; text-align:right;">{row["quality_composite"]:.2f}</div>
            <div style="color:{momentum_color}; text-align:right;">{row["momentum_composite"]:.2f}</div>
            <div style="color:{revision_color}; text-align:right;">{row["revision_composite"]:.2f}</div>
        </div>
        """

        row_html_blocks.append(row_html)

    body_html = f"""
    <div style="
        max-height: 520px;
        overflow-y: auto;
        border-left: 1px solid {Colors.BORDER};
        border-right: 1px solid {Colors.BORDER};
        border-bottom: 1px solid {Colors.BORDER};
        background: {Colors.BG_CARD};
    ">
        {''.join(row_html_blocks)}
    </div>
    """

    export_btn = widgets.Button(
        description="Export to CSV",
        button_style="",
        layout=widgets.Layout(width="150px", margin="8px 0 0 0")
    )

    if on_export:
        export_btn.on_click(on_export)

    table = widgets.VBox(
        [
            widgets.HTML(value=table_header_html),
            widgets.HTML(value=body_html),
        ],
        layout=widgets.Layout(width="100%")
    )

    return widgets.VBox([header, table, export_btn], layout=widgets.Layout(width="100%"))
