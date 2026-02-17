
import pandas as pd

# ============================================================================
# CONSISTENT COLOR SYSTEM
# ============================================================================

class Colors:
    """Semantic color system - consistent everywhere"""
    
    BG_DARK = '#0a0e1a'
    BG_CARD = '#141b2d'
    BG_HOVER = '#1a2332'
    
    BORDER = '#2d3748'
    BORDER_LIGHT = '#4a5568'
    
    TEXT_PRIMARY = '#e2e8f0'
    TEXT_SECONDARY = '#94a3b8'
    TEXT_MUTED = '#64748b'
    
    # Semantic colors - USE CONSISTENTLY
    POSITIVE = '#10b981'
    NEGATIVE = '#ef4444'
    NEUTRAL = '#6b7280'
    HIGHLIGHT = '#3b82f6'
    WARNING = '#f59e0b'
    INFO = '#06b6d4'
    
    @staticmethod
    def get_performance_color(value: float, threshold: float = 0) -> str:
        """Consistent color for performance metrics"""
        if value > threshold:
            return Colors.POSITIVE
        elif value < threshold:
            return Colors.NEGATIVE
        else:
            return Colors.NEUTRAL

# ============================================================================
# DESIGN COMPONENTS
# ============================================================================

class ProDesign:
    """Professional design system"""
    
    @staticmethod
    def metric_card(value: str, label: str, color: str = None, tooltip: str = "") -> str:
        color = color or Colors.TEXT_PRIMARY
        tooltip_html = f"title='{tooltip}'" if tooltip else ""
        return f"""
        <div style='background: {Colors.BG_CARD}; padding: 20px; border: 1px solid {Colors.BORDER};
                    margin: 0; text-align: center; min-width: 120px; cursor: help;' {tooltip_html}>
            <div style='font-size: 32px; font-weight: 700; color: {color}; 
                       font-family: "SF Mono", Monaco, monospace; margin-bottom: 8px;'>{value}</div>
            <div style='font-size: 11px; color: {Colors.TEXT_SECONDARY}; 
                       text-transform: uppercase; letter-spacing: 1px; font-weight: 500;'>{label}</div>
        </div>
        """
    
    @staticmethod
    def section_header(title: str, subtitle: str = "", tooltip: str = "") -> str:
        subtitle_html = f"<div style='color: {Colors.TEXT_MUTED}; font-size: 12px; margin-top: 4px;'>{subtitle}</div>" if subtitle else ""
        tooltip_icon = f" <span style='color: {Colors.INFO}; cursor: help; font-size: 10px;' title='{tooltip}'>i</span>" if tooltip else ""
        return f"""
        <div style='margin-bottom: 16px; padding-bottom: 10px; border-bottom: 1px solid {Colors.BORDER};'>
            <div style='font-size: 14px; font-weight: 600; color: {Colors.TEXT_PRIMARY};'>
                {title}{tooltip_icon}
            </div>
            {subtitle_html}
        </div>
        """

    @staticmethod
    def control_section_label(text: str, tooltip: str = "") -> str:
        tooltip_icon = f" <span style='color: {Colors.INFO}; cursor: help;' title='{tooltip}'>i</span>" if tooltip else ""
        return f"""
        <div style='margin-bottom: 10px;'>
            <div style='font-size: 10px; color: {Colors.TEXT_MUTED}; text-transform: uppercase; 
                        letter-spacing: 0.8px; font-weight: 600; 
                        border-bottom: 1px solid {Colors.BORDER}; padding-bottom: 6px;
                        max-width: fit-content;'>
                {text}{tooltip_icon}
            </div>
        </div>
        """
    
    # @staticmethod
    # def control_section_label(text: str, tooltip: str = "") -> str:
    #     tooltip_icon = f" <span style='color: {Colors.INFO}; cursor: help;' title='{tooltip}'>i</span>" if tooltip else ""
    #     return f"""
    #     <div style='font-size: 10px; color: {Colors.TEXT_MUTED}; text-transform: uppercase; 
    #                 letter-spacing: 0.8px; margin-bottom: 10px; font-weight: 600; 
    #                 border-bottom: 1px solid {Colors.BORDER}; padding-bottom: 6px;'>
    #         {text}{tooltip_icon}
    #     </div>
    #     """
    
    @staticmethod
    def explainer_box(text: str) -> str:
        return f"""
        <div style='background: {Colors.BG_CARD}; border-left: 3px solid {Colors.HIGHLIGHT};
                    padding: 12px 16px; margin: 12px 0; font-size: 12px;
                    color: {Colors.TEXT_SECONDARY}; line-height: 1.6;'>{text}</div>
        """
    
    @staticmethod
    def ranking_table(df: pd.DataFrame, selected: str = None, max_height: str = None, 
                     sortable: bool = True, clickable: bool = True, enable_select: bool = False,
                     dashboard_ref = None) -> str:
        """Enhanced table with inline button clicks for stock selection"""
        height_style = f"max-height: {max_height}; overflow-y: auto;" if max_height else ""
        
        html = f"""
        <style>
            .pro-table {{ width: 100%; border-collapse: collapse; 
                font-family: "SF Mono", Monaco, monospace; font-size: 12px;
                background: {Colors.BG_CARD}; border: 1px solid {Colors.BORDER}; }}
            .pro-table thead {{ background: {Colors.BG_DARK};
                border-bottom: 1px solid {Colors.BORDER_LIGHT};
                position: sticky; top: 0; z-index: 10; }}
            .pro-table th {{ padding: 12px 14px; text-align: left; font-weight: 600;
                color: {Colors.TEXT_SECONDARY}; font-size: 10px;
                text-transform: uppercase; letter-spacing: 0.5px; }}
            .pro-table td {{ padding: 10px 14px; border-bottom: 1px solid {Colors.BORDER};
                color: {Colors.TEXT_PRIMARY}; }}
            .pro-table tbody tr:hover {{ background: {Colors.BG_HOVER}; }}
            .pro-table tbody tr.selected {{ background: rgba(59, 130, 246, 0.15);
                border-left: 3px solid {Colors.HIGHLIGHT}; }}
            .pro-table .pos {{ color: {Colors.POSITIVE}; font-weight: 600; }}
            .pro-table .neg {{ color: {Colors.NEGATIVE}; font-weight: 600; }}
            .pro-table .neutral {{ color: {Colors.NEUTRAL}; }}
            .pro-table .decile-1 {{ color: {Colors.POSITIVE}; font-weight: 700; }}
            .pro-table .decile-2 {{ color: {Colors.POSITIVE}; }}
            .pro-table .decile-9 {{ color: {Colors.NEGATIVE}; }}
            .pro-table .decile-10 {{ color: {Colors.NEGATIVE}; font-weight: 700; }}
            .select-btn {{ background: {Colors.HIGHLIGHT}; color: white; border: none; 
                          padding: 4px 8px; border-radius: 2px; cursor: pointer; font-size: 10px; }}
            .select-btn:hover {{ background: #2563eb; }}
        </style>
        <div style='{height_style}'>
        <table class="pro-table"><thead><tr>
        """
        
        # Add select column if enabled
        if enable_select:
            html += "<th>SELECT</th>"
        
        for col in df.columns:
            sort_icon = " (sortable)" if sortable else ""
            html += f"<th>{col.replace('_', ' ').upper()}</th>"
        html += "</tr></thead><tbody>"
        
        for idx, row in df.iterrows():
            row_class = "selected" if selected and str(row.get('ticker', '')) == str(selected) else ""
            html += f"<tr class='{row_class}'>"
            
            # Add select button if enabled
            if enable_select and 'ticker' in row.index:
                html += f"<td><button class='select-btn' onclick='return false;'>View</button></td>"
            
            for col in df.columns:
                val = row[col]
                cell_class = ""
                
                if col == 'triage_decile':
                    cell_class = f" class='decile-{int(val)}'"
                    val = int(val)
                elif isinstance(val, float):
                    if any(x in col for x in ['composite', 'divergence', 'score', 'alpha', 'return', 'ic', 'spread', 'revision']):
                        cell_class = f" class='{'pos' if val > 0 else 'neg' if val < 0 else 'neutral'}'"
                    val = f"{val:.2f}"
                
                html += f"<td{cell_class}>{val}</td>"
            html += "</tr>"
        
        html += "</tbody></table></div>"
        return html
    
    @staticmethod
    def plotly_layout(title: str, subtitle: str = "", height: int = 400) -> dict:
        title_text = f"<b>{title}</b>"
        if subtitle:
            title_text += f"<br><sub style='font-size: 11px; color: {Colors.TEXT_MUTED};'>{subtitle}</sub>"
        
        return dict(
            template='plotly_dark',
            title=dict(text=title_text, font=dict(size=14, color=Colors.TEXT_PRIMARY), x=0, xanchor='left'),
            paper_bgcolor=Colors.BG_CARD, plot_bgcolor=Colors.BG_DARK,
            font=dict(family="system-ui, sans-serif", color=Colors.TEXT_SECONDARY, size=11),
            height=height, margin=dict(l=60, r=30, t=60, b=50), hovermode='closest',
            xaxis=dict(gridcolor=Colors.BORDER, zerolinecolor=Colors.BORDER_LIGHT, 
                      showline=True, linecolor=Colors.BORDER_LIGHT),
            yaxis=dict(gridcolor=Colors.BORDER, zerolinecolor=Colors.BORDER_LIGHT,
                      showline=True, linecolor=Colors.BORDER_LIGHT)
        )


