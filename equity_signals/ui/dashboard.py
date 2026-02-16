"""
Professional Equity Research Dashboard
Final Phase 3 Architecture

Dashboard:
    - Owns state
    - Owns layout rendering
    - NO callbacks
    - NO figure mutation
    - NO update_all()

Controller:
    - Owns all callbacks
    - Owns all selective updates
"""

import pandas as pd
import plotly.graph_objects as go
import ipywidgets as widgets
from ipywidgets import VBox, HTML, Tab
import warnings
import io

warnings.filterwarnings('ignore')

from equity_research_system import EquityResearchPipeline

# Analytics
from analytics.deciles import assign_deciles
from analytics.returns import calculate_returns_and_alpha
# from analytics.fundamentals import add_fundamental_data
from analytics.signal_quality import calculate_signal_quality
from analytics.change_detection import detect_changes

# UI
from ui.components import Colors, ProDesign
from ui.controls import create_controls_accordion
from ui.tabs import (
    create_overview_tab,
    create_change_detection_tab,
    create_stock_tab,
    create_raw_factors_tab,
    create_peer_comparison_tab
)

from ui.services.stock_data_service import StockDataService



class ProfessionalDashboard:

    # ---------------------------------------------------
    # Initialization
    # ---------------------------------------------------

    def __init__(self, pipeline: EquityResearchPipeline):

        self.pipeline = pipeline

        # Run initial pipeline
        self.data = assign_deciles(pipeline.triage_scores)
        # self.data = calculate_returns_and_alpha(self.data)
        # self.data = add_fundamental_data(self.data)

        self.signal_quality = calculate_signal_quality(
            self.data,
            pipeline.price_data
        )
        self.changes = detect_changes(self.data, self.pipeline.composite_history)
        self.changes["score_change"] = self.changes["score_change"].fillna(0)
        self.changes["decile_change"] = self.changes["decile_change"].fillna(0)


        # State
        self.selected_ticker = None
        self.selected_factors = ['triage_score']
        self.selected_raw_factors = []
        self.comparison_tickers = []

        self.weights = {
            "value": 0.3,
            "quality": 0.3,
            "momentum": 0.20,
            "revision": 0.20,
            # "conviction": 0.10
        }

        # Registry for ChartCards
        self.ui = {
            "cards": {}
        }
        
        self.controller = None  # will be attached externally
        self.data_service = StockDataService(self.data)

    # ---------------------------------------------------
    # Header
    # ---------------------------------------------------
    
    def create_header_stats(self):
    
        current_ic = self.signal_quality['ic']['triage_score']
    
        stats_html = f"""
        <div style='display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; padding: 20px 32px;
                    background: {Colors.BG_DARK}; border-bottom: 1px solid {Colors.BORDER};'>
            {ProDesign.metric_card(str(len(self.data)), 'Total Stocks')}
            {ProDesign.metric_card(str((self.data['triage_decile'] <= 2).sum()), 'Top Tier', Colors.POSITIVE)}
            {ProDesign.metric_card(str((self.data['triage_decile'] >= 9).sum()), 'Bottom Tier', Colors.NEGATIVE)}
            {ProDesign.metric_card(str(self.data['sector'].nunique()), 'Sectors')}
            {ProDesign.metric_card(f"{current_ic:.3f}", 'Model IC',
                                   Colors.get_performance_color(current_ic, 0.10))}
        </div>
        """
    
        return HTML(value=stats_html)

    def create_header(self):
    
        title_html = f"""
        <div style='background: linear-gradient(135deg, {Colors.BG_DARK} 0%, {Colors.BG_CARD} 100%); 
                    padding: 24px 32px; margin-bottom: 0; border-bottom: 1px solid {Colors.BORDER};'>
            <div style='color: {Colors.TEXT_PRIMARY}; font-size: 20px; font-weight: 700; margin-bottom: 4px;'>
                Equity Research Dashboard
            </div>
            <div style='color: {Colors.TEXT_MUTED}; font-size: 12px;'>
                Quantitative + Fundamental Signal Analysis
            </div>
        </div>
        """
        stats = self.create_header_stats()
        self.header_stats = stats
    
        return VBox([
            HTML(value=title_html),
            stats
        ])

        #return VBox([HTML(value=title_html + stats_html)])


    

    # def create_header(self) -> VBox:

    #     title_html = f"""
    #     <div style='background: linear-gradient(135deg, {Colors.BG_DARK} 0%, {Colors.BG_CARD} 100%); 
    #                 padding: 24px 32px; margin-bottom: 0; border-bottom: 1px solid {Colors.BORDER};'>
    #         <div style='color: {Colors.TEXT_PRIMARY}; font-size: 20px; font-weight: 700; margin-bottom: 4px;'>
    #             Equity Research Dashboard
    #         </div>
    #         <div style='color: {Colors.TEXT_MUTED}; font-size: 12px;'>
    #             Quantitative + Fundamental Signal Analysis
    #         </div>
    #     </div>
    #     """

    #     current_ic = self.signal_quality['ic']['triage_score']

    #     stats_html = f"""
    #     <div style='display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; padding: 20px 32px;
    #                 background: {Colors.BG_DARK}; border-bottom: 1px solid {Colors.BORDER};'>
    #         {ProDesign.metric_card(str(len(self.data)), 'Total Stocks')}
    #         {ProDesign.metric_card(str((self.data['triage_decile'] <= 2).sum()), 'Top Tier', Colors.POSITIVE)}
    #         {ProDesign.metric_card(str((self.data['triage_decile'] >= 9).sum()), 'Bottom Tier', Colors.NEGATIVE)}
    #         {ProDesign.metric_card(str(self.data['sector'].nunique()), 'Sectors')}
    #         {ProDesign.metric_card(f"{current_ic:.3f}", 'Model IC',
    #                                Colors.get_performance_color(current_ic, 0.10))}
    #     </div>
    #     """

    #     return VBox([HTML(value=title_html + stats_html)])

    # ---------------------------------------------------
    # Recalculate (called by controller)
    # ---------------------------------------------------

    def recalculate_pipeline(self):

        # raw = self.pipeline.run_full_pipeline(self.weights)

        # DO NOT call full pipeline again
        
        df = self.data.copy()
        
        df["triage_score"] = (
            self.weights["value"] * df["value_composite"] +
            self.weights["quality"] * df["quality_composite"] +
            self.weights["momentum"] * df["momentum_composite"] +
            self.weights["revision"] * df["revision_composite"]
        )
        
        df = assign_deciles(df)
        
        self.data = df
        
        self.signal_quality = calculate_signal_quality(
            self.data,
            self.pipeline.price_data
        )
        
        self.changes = detect_changes(
            self.data,
            self.pipeline.composite_history
        )

        self.changes["score_change"] = self.changes["score_change"].fillna(0)
        self.changes["decile_change"] = self.changes["decile_change"].fillna(0)


    # ---------------------------------------------------
    # Layout Rendering
    # ---------------------------------------------------

    def _render_layout(self):

        self.header = self.create_header()
        header = self.header

        controls = create_controls_accordion(self)

        tabs = Tab()
        tabs.children = [
            create_overview_tab(self).render(),
            create_change_detection_tab(self).render(),
            create_stock_tab(self).render(),
            create_raw_factors_tab(self).render(),
            create_peer_comparison_tab(self).render()
        ]

        tabs.titles = [
            'Overview',
            'Change Detection',
            'Stock Analysis',
            'Raw Factors',
            'Peer Comparison'
        ]

        self.root.children = [header, controls, tabs]

    # ---------------------------------------------------
    # Build
    # ---------------------------------------------------

    def build(self) -> VBox:

        self.root = VBox(layout=widgets.Layout(
            width='100%',
            background_color=Colors.BG_DARK,
            padding='0'
        ))

        self._render_layout()

        return self.root

    def replace_card_widget(self, card_id, widget):
        card = self.ui["cards"].get(card_id)
        if card:
            card.replace_widget(widget)

