# Equity Research Dashboard - Project Summary

## Project Overview

A professional institutional-grade equity research dashboard built with Python, combining quantitative signals with fundamental analysis. The system integrates value, quality, momentum, and analyst revision factors to generate actionable stock rankings with full explainability.

**Current State:** Fully functional with simulated data, ready for Bloomberg BQL integration

---

## Architecture

### Two-File Structure

1. **equity_research_system.py** - Data pipeline and signal calculation
   - Clean separation: data retrieval, signal calculation, scoring
   - BQL integration points clearly marked with `### BQL INTEGRATION ###`
   - Modular design allows swapping simulated data with real data without changing logic

2. **equity_dashboard_pro.py** - Visualization and UI
   - Pure Python/HTML/CSS (no JavaScript)
   - ipywidgets + Plotly for interactive components
   - Accordion controls at top (not side panel)
   - 5 comprehensive tabs

---

## Key Features Implemented

### 1. Signal Quality Metrics
**Location:** Overview tab

- **Information Coefficient (IC)** for each factor
  - Measures predictive strength (correlation between signal and forward returns)
  - IC > 0.15 = strong, IC > 0.10 = working, IC < 0 = reversing
  - Calculated for: Value, Quality, Momentum, Revision, Triage Score

- **Hit Rates** by decile
  - % of top decile stocks that outperformed benchmark
  - Shows model effectiveness

- **Decile Spread**
  - Average return of top decile - bottom decile
  - Shows actual alpha captured

**Purpose:** Validates the model is working, builds PM confidence

---

### 2. Factor Timing Indicators
**Location:** Overview tab

- Bar chart showing IC by factor
- Color-coded: Green (working), Red (not working)
- Threshold line at IC = 0.10 for "strong signal"
- Updates when weights are recalculated

**Purpose:** Critical for Demo Story #3 - shows when to adjust factor weights (e.g., momentum stops working)

---

### 3. Change Detection & Alerts
**Location:** Dedicated tab

Three tables tracking significant changes vs previous period:

- **Large Upgrades:** Stocks that jumped 3+ deciles
- **Large Downgrades:** Stocks that dropped 3+ deciles  
- **New Top Tier Entrants:** Stocks that moved into deciles 1-2

**Purpose:** Surfaces what requires attention without scanning 500 stocks

---

### 4. Fundamental Deep Dive
**Location:** Stock Analysis tab

**Comprehensive fundamental context:**

- **Earnings Calendar**
  - Next earnings report date
  - Days until report
  - Warning color if < 30 days

- **Estimate Revision Trends** (KEY ENHANCEMENT)
  - EPS revisions: 7, 30, 60, 90 day periods
  - Target price revisions: 30, 90 day periods
  - Trend classification: "Accelerating Up", "Improving", "Declining", "Deteriorating", "Mixed"
  - Visual chart showing revision history

- **Analyst Coverage**
  - Current analyst count
  - Recent change in coverage
  - Estimate consensus quality (High/Medium/Low agreement)

- **Peer Relative Valuation**
  - P/E vs sector average
  - EV/EBITDA vs sector average
  - FCF Yield vs sector average
  - Color-coded: cheaper = green, expensive = red

**Purpose:** Validates WHY a signal fired, helps analysts understand context

---

### 5. Returns & Alpha Analysis
**Location:** Stock Analysis tab

- **Returns Comparison Chart**
  - Stock vs S&P 500 benchmark vs sector average
  - 1 month, 3 month, YTD periods
  - Side-by-side bars

- **Alpha Generation Chart**
  - Alpha vs S&P 500
  - Alpha vs sector
  - Shows excess returns

**Purpose:** Performance attribution and relative outperformance

---

### 6. Factor Attribution & History
**Location:** Stock Analysis tab

- **Waterfall Chart:** Shows weighted contribution of each factor to final score
- **Composite Factor History:** Chart 90-day trends for selected factors
- **Raw Factor History:** Chart individual raw signals (e.g., value_ev_ebitda)

**Multi-select controls allow charting:**
- Composites: triage_score, value_composite, quality_composite, momentum_composite, weighted_divergence
- Raw factors: All 11 individual signals (value: 3, quality: 5, momentum: 3)

---

### 7. Peer Comparison
**Location:** Dedicated tab (Tab 5)

- **Side-by-side bar chart:** Compare 2-5 selected stocks across all factors
- **Sector heatmap:** Average factor scores by sector, identify rotation opportunities

**Purpose:** Relative analysis, helps PMs compare alternatives

---

### 8. Raw Factors Display
**Location:** Dedicated tab (Tab 4)

All underlying signals that compose the final score:

- **Value Factors (3):** EV/EBITDA (inv), FCF Yield, P/E (inv)
  - Weights: 40%, 40%, 20%
  
- **Quality Factors (5):** ROIC, ROIC Stability, Gross Margin, Leverage (inv), Interest Coverage
  - Weights: 30%, 20%, 20%, 15%, 15%
  
- **Momentum Factors (3):** 12-1 month, 6-1 month, 3-1 month returns

Each shown with z-score and weight

**Purpose:** Full transparency into score composition, debugging

---

### 9. Interactive Controls
**Location:** Accordion at top of dashboard

**5 column layout:**

1. **Stock Selection**
   - Dropdown with all 500 tickers
   - Auto-syncs with button clicks

2. **Chart Composite Factors**
   - Multi-select for factor history charts

3. **Chart Raw Factors**
   - Multi-select for raw signal charts

4. **Compare Stocks**
   - Multi-select 2-5 stocks for peer comparison

5. **Factor Weights**
   - Sliders for Value, Quality, Momentum
   - Revision auto-calculated (remainder to 100%)
   - "Recalculate Scores" button
   - Projected IC label shows expected change

**Accordion starts collapsed** to maximize screen space

---

### 10. Working Stock Selection (Pure Python)
**Implementation:** Button-based selection

Each top stock has a "View {TICKER}" button:
- Click button → loads that stock
- Button turns blue ('info' style) when selected
- Syncs with dropdown selector
- All charts update automatically

**No JavaScript required** - uses ipywidgets event handlers

---

### 11. Professional Design System

**Color Consistency:**
```python
Colors.POSITIVE = '#10b981'  # Green - always for good performance
Colors.NEGATIVE = '#ef4444'  # Red - always for bad performance
Colors.NEUTRAL = '#6b7280'   # Gray - neutral
Colors.HIGHLIGHT = '#3b82f6' # Blue - selection/focus
Colors.WARNING = '#f59e0b'   # Amber - attention
Colors.INFO = '#06b6d4'      # Cyan - informational
```

Used consistently across ALL charts, tables, and metrics

**Visual Language:**
- Dark theme (professional)
- Sharp borders (no rounded corners)
- Monospace fonts for numbers
- Sticky table headers
- Hover states on all rows
- Tooltips on key metrics

---

## Data Model

### Decile System (IMPORTANT)
**1 = Best (top 10%), 10 = Worst (bottom 10%)**

Decile assignment uses **realistic distribution** (not equal buckets):
- Deciles 1-2: ~50-75 stocks (rare outliers)
- Deciles 3-8: ~250-300 stocks (most cluster here)
- Deciles 9-10: ~50-75 stocks (bottom outliers)

Uses percentile bins: [0, 5, 15, 25, 35, 50, 65, 75, 85, 95, 100]

### Factor Calculation Methodology

**All factors are sector-neutralized** (z-scored within sector)
- Ensures fair comparison across industries
- Value stock in Tech vs Healthcare apples-to-apples

**Weighting Scheme (default):**
- Value: 25%
- Quality: 25%
- Momentum: 20%
- Analyst Revision: 20%
- Conviction: 10%

**Final triage score** is weighted sum of all factor composites

---

## Current Data (Simulated)

### Universe
- 500 stocks (simulates S&P 500)
- 11 sectors with realistic weights (Tech 28%, Healthcare 13%, etc.)
- Tickers: TICK000 - TICK499

### Fundamental Data
- **Valuation:** EV/EBITDA, FCF Yield, P/E
- **Quality:** ROIC, ROIC Stability, Gross Margin, Debt/Equity, Interest Coverage
- **Momentum:** 252-day price history, returns calculated 12-1mo, 6-1mo, 3-1mo
- **Estimates:** Consensus EPS, target price, analyst count, internal forecasts
- **Revisions:** 7d, 30d, 60d, 90d EPS changes
- **Returns:** 1m, 3m, YTD stock performance
- **Alpha:** vs S&P 500 and sector

All generated with realistic distributions and correlations

---

## Demo Story #3: Factor Rotation Play

**Narrative:** Quant analyst adjusts strategy weights based on factor performance

### Act 1: Diagnose (Overview Tab)
1. Open dashboard
2. Check **Signal Quality Metrics** panel
   - IC table shows: Momentum IC = -0.05 (NEGATIVE!)
   - Quality IC = +0.25 (strong)
   - Value IC = +0.08 (working)
3. **Factor Timing chart** visualizes this
   - Momentum bar is RED below zero line
   - Quality bar is GREEN above 0.10 threshold
4. **Conclusion:** "Momentum is reversing, quality is working"

### Act 2: Hypothesize (Controls)
5. Expand accordion controls
6. Adjust factor weights:
   - Momentum: 20% → 10% (reduce failing factor)
   - Quality: 25% → 35% (increase working factor)
   - Value: 25% → 25% (keep stable)
7. **Projected IC label** shows expected change before clicking

### Act 3: Recalibrate
8. Click "Recalculate Scores"
   - Button shows "Calculating..."
   - New scores computed with adjusted weights
9. **IC updates:** was 0.18, now 0.24 (+0.06!)
10. Projected IC label: "IC changed: +0.06 (now 0.24)" in GREEN

### Act 4: Validate (Change Detection Tab)
11. Switch to "Change Detection" tab
12. Review tables:
    - **Large Upgrades:** New quality-driven stocks moved into top tier
    - **Large Downgrades:** Old momentum-driven stocks dropped
13. Click on upgraded stocks to analyze

### Act 5: Compare (Peer Comparison Tab)
14. Select old #1 stock (momentum-driven) in controls
15. Stock Analysis tab shows:
    - Factor waterfall: Momentum = +0.48 (huge), Quality = +0.09 (weak)
16. Select new #1 stock (quality-driven)
    - Factor waterfall: Quality = +0.62 (strong), Value = +0.31 (good), Momentum = +0.12 (modest)
17. Go to Peer Comparison tab
18. Multi-select both stocks to see side-by-side comparison

### Conclusion
"New portfolio is more balanced and matches current market regime. IC improvement validates strategy shift."

**This story demonstrates:**
- Model validation (Signal Quality)
- Adaptive strategy (Factor Timing)
- Real-time recalibration (Controls)
- Change tracking (Alerts)
- Comparative analysis (Peer Comparison)

---

## File Structure

```
equity_research_system.py (442 lines)
├── DataProvider class
│   ├── get_universe() ### BQL INTEGRATION ###
│   ├── get_pricing_data() ### BQL INTEGRATION ###
│   ├── get_fundamental_data() ### BQL INTEGRATION ###
│   ├── get_estimate_data() ### BQL INTEGRATION ###
│   └── get_internal_research() ### Internal DB ###
├── SignalEngine class
│   ├── zscore_by_sector()
│   ├── calculate_momentum()
│   ├── calculate_value_factors()
│   ├── calculate_quality_factors()
│   └── calculate_revision_signal()
└── EquityResearchPipeline class
    └── run_full_pipeline()

equity_dashboard_pro.py (~1400 lines)
├── Colors class (semantic color system)
├── ProDesign class (UI components)
├── Data enhancement functions
│   ├── assign_deciles()
│   ├── calculate_returns_and_alpha()
│   ├── add_fundamental_data()
│   ├── calculate_signal_quality()
│   └── detect_changes()
├── DashboardViz class (chart/table generators)
│   ├── create_signal_quality_panel()
│   ├── create_factor_timing_chart()
│   ├── create_change_detection_table()
│   ├── create_fundamental_deep_dive()
│   ├── create_estimate_revision_chart()
│   ├── create_returns_comparison()
│   ├── create_alpha_chart()
│   ├── create_factor_waterfall()
│   ├── create_peer_comparison()
│   └── create_sector_heatmap()
└── ProfessionalDashboard class
    ├── create_header()
    ├── create_controls_accordion()
    ├── create_top_stocks_with_buttons()
    ├── create_overview_tab()
    ├── create_change_detection_tab()
    ├── create_stock_tab()
    ├── create_raw_factors_tab()
    ├── create_peer_comparison_tab()
    └── Event handlers + update methods
```

---

## BQL Integration Points

### Currently Marked in equity_research_system.py

Each data method has a clearly marked section:
```python
### BQL INTEGRATION ###
Replace with:
    import bql
    bq = bql.Service()
    
    query = bq.data.ev_to_ebitda()
    # ... specific BQL query
    
    data = bq.execute(query, tickers)
    
    # Format to match expected columns
    return formatted_df
```

**Methods ready for BQL:**
1. `get_universe()` - Tickers, names, sectors, market caps
2. `get_pricing_data()` - Historical prices
3. `get_fundamental_data()` - Valuation and quality metrics
4. `get_estimate_data()` - Consensus estimates
5. `get_internal_research()` - Internal analyst forecasts (from internal DB)

---

## Next Steps: BQL Integration Plan

### Phase 1: Universe & Descriptive Data (START HERE)
**Goal:** Replace simulated tickers with real S&P 500 constituents

**Tasks:**
1. **Test BQL connection**
   ```python
   import bql
   bq = bql.Service()
   # Test simple query
   ```

2. **Replace `get_universe()` method**
   - Query: `bq.univ.members('SPX Index')`
   - Fields needed:
     - Ticker symbols
     - Company names
     - GICS sectors (or BICS)
     - Market capitalization
   - Return DataFrame matching existing structure:
     ```python
     pd.DataFrame({
         'ticker': [...],
         'name': [...],
         'sector': [...],
         'market_cap': [...]
     })
     ```

3. **Validate**
   - Run pipeline with real tickers
   - Verify all 500 stocks load
   - Check sector distribution looks reasonable
   - **Dashboard should still work with simulated factor data**

**Acceptance Criteria:**
- Dashboard loads with real company names (not "Company 1")
- Real sectors appear in filters
- All other functionality unchanged

---

### Phase 2: Pricing Data & Momentum Factors
**Goal:** Real price history for momentum calculations

**Tasks:**
1. **Replace `get_pricing_data()` method**
   - Query: `bq.data.px_last(dates=bq.func.range('-252d', '0d'))`
   - Return: ticker, date, close, volume

2. **Keep `calculate_momentum()` unchanged**
   - Same logic, now real prices
   - 12-1, 6-1, 3-1 month returns

3. **Validate**
   - Momentum composites look realistic
   - Factor Timing chart shows real IC
   - Charts update correctly

---

### Phase 3: Fundamental Data (Value & Quality)
**Goal:** Real valuation and quality metrics

**Tasks:**
1. **Replace `get_fundamental_data()` method**
   
   **Value metrics:**
   - `bq.data.ev_to_ebitda()` → ev_ebitda
   - `bq.data.free_cash_flow_yield()` → fcf_yield
   - `bq.data.pe_ratio()` → pe_ratio
   
   **Quality metrics:**
   - `bq.data.return_on_invested_capital()` → roic
   - `bq.data.gross_margin()` → gross_margin
   - `bq.data.debt_to_equity()` → debt_to_equity
   - `bq.data.interest_coverage()` → interest_coverage
   - Calculate `roic_stability` from historical ROIC std dev

2. **Keep `calculate_value_factors()` unchanged**
   - Same transformations (invert ratios, z-score)

3. **Keep `calculate_quality_factors()` unchanged**
   - Same weighting logic

4. **Validate**
   - Value/Quality composites reasonable
   - Raw Factors tab shows real z-scores
   - Waterfall chart attribution looks correct

---

### Phase 4: Estimate Data & Revisions
**Goal:** Real analyst consensus and revision trends

**Tasks:**
1. **Replace `get_estimate_data()` method**
   - `bq.data.best_eps()` → consensus_eps
   - `bq.data.best_target_price()` → consensus_target
   - `bq.data.analyst_count()` → analyst_count
   - `bq.data.estimate_std()` → estimate_std

2. **Add historical estimate queries for revisions**
   - Query EPS estimates at t-7d, t-30d, t-60d, t-90d
   - Calculate % change → eps_revision_7d, etc.
   - Same for target price revisions

3. **Validate**
   - Estimate Revision chart shows real trends
   - Fundamental Deep Dive panel displays accurate data
   - "Accelerating Up" / "Deteriorating" classifications make sense

---

### Phase 5: Returns & Alpha Calculations
**Goal:** Real performance metrics

**Tasks:**
1. **Calculate real returns** from price data
   - 1m, 3m, YTD using actual dates
   - Benchmark returns from SPX Index

2. **Calculate sector returns**
   - Average by sector for alpha calculation

3. **Update `calculate_returns_and_alpha()`**
   - Replace simulated with real calculations

4. **Validate**
   - Returns Comparison chart accurate
   - Alpha chart makes sense vs benchmark

---

### Phase 6: Signal Quality Backtesting
**Goal:** Real IC calculation from historical data

**Tasks:**
1. **Add historical scoring**
   - Run pipeline on data from t-30d, t-60d, t-90d
   - Store historical rankings

2. **Calculate real IC**
   - Correlate historical scores with actual forward returns
   - ic_value = corr(value_score_t30d, return_t30d_to_t0d)

3. **Replace `calculate_signal_quality()` with backtest results**

4. **Validate**
   - Signal Quality panel shows real predictive strength
   - Factor Timing chart reflects actual market conditions

---

### Phase 7: Internal Research Integration (Optional)
**Goal:** Connect to proprietary analyst database

**Tasks:**
1. **Replace `get_internal_research()` method**
   - Query internal SQL/MongoDB/Snowflake
   - Fields: internal_eps, internal_target, conviction_score

2. **Keep `calculate_revision_signal()` unchanged**
   - Same divergence calculations

---

## Integration Best Practices

### 1. Incremental Approach
- Do ONE phase at a time
- Test thoroughly before moving to next
- Keep dashboard working at each step

### 2. Error Handling
Add robust error handling to BQL queries:
```python
try:
    data = bq.execute(query, tickers)
except Exception as e:
    print(f"BQL query failed: {e}")
    # Fall back to simulated data
    return simulate_fallback_data()
```

### 3. Data Validation
After each BQL integration:
- Check for nulls/NaNs
- Verify data ranges are reasonable
- Ensure DataFrame structure matches expected
- Test with subset of tickers first

### 4. Caching Strategy
BQL queries can be slow - add caching:
```python
import pickle
from pathlib import Path

def get_cached_or_fetch(cache_file, fetch_function, *args):
    cache_path = Path(cache_file)
    if cache_path.exists():
        with open(cache_path, 'rb') as f:
            return pickle.load(f)
    
    data = fetch_function(*args)
    with open(cache_path, 'wb') as f:
        pickle.dump(data, f)
    
    return data
```

### 5. Maintaining Compatibility
Keep method signatures identical:
```python
def get_fundamental_data(tickers: List[str]) -> pd.DataFrame:
    """
    Get fundamental data for valuation and quality factors
    
    Returns DataFrame with columns:
        ticker, ev_ebitda, fcf_yield, pe_ratio, roic, 
        roic_stability, gross_margin, debt_to_equity, interest_coverage
    """
    # BQL implementation here
    # Must return same structure as simulated version
```

---

## Common Issues & Solutions

### Issue: BQL returns NaN for some stocks
**Solution:** Fill with sector median
```python
df['ev_ebitda'] = df.groupby('sector')['ev_ebitda'].transform(
    lambda x: x.fillna(x.median())
)
```

### Issue: Historical data incomplete
**Solution:** Use `fill='prev'` in BQL date range

### Issue: Dashboard slow with real data
**Solutions:**
- Cache BQL results
- Lazy load charts (only update visible tab)
- Use `continuous_update=False` on sliders

### Issue: Sector names don't match
**Solution:** Create mapping dictionary
```python
SECTOR_MAP = {
    'Information Technology': 'Technology',
    'Health Care': 'Healthcare',
    # ... etc
}
```

---

## Testing Checklist

After each integration phase:

- [ ] Dashboard loads without errors
- [ ] All 5 tabs render correctly
- [ ] Stock selection works (dropdown + buttons)
- [ ] Charts update when stock selected
- [ ] Factor history charts work
- [ ] Raw factors display correctly
- [ ] Peer comparison functions
- [ ] Recalculate button works
- [ ] Export CSV works
- [ ] Signal quality metrics reasonable
- [ ] Change detection shows sensible results
- [ ] Tooltips display
- [ ] Color consistency maintained
- [ ] No console errors or warnings

---

## Prompt for Next Session

**Copy this to start your next session:**

```
I'm continuing development on an institutional equity research dashboard. I have two Python files:

1. equity_research_system.py - Data pipeline with BQL integration points
2. equity_dashboard_pro.py - Interactive dashboard (ipywidgets + Plotly)

Current state: Fully functional with simulated data. All features working:
- 5 tabs (Overview, Change Detection, Stock Analysis, Raw Factors, Peer Comparison)
- Signal quality metrics (IC, hit rates, decile spread)
- Factor timing indicators
- Fundamental deep dive with estimate revisions
- Working stock selection via buttons
- Professional dark theme, consistent colors

Next step: Phase 1 BQL Integration - Universe & Descriptive Data

Please help me:
1. Replace the get_universe() method in equity_research_system.py with real BQL queries
2. Query S&P 500 constituents from Bloomberg
3. Get: ticker symbols, company names, GICS sectors, market caps
4. Maintain the exact DataFrame structure so dashboard still works
5. Add proper error handling and data validation

The goal is to have real company names and sectors appear in the dashboard while keeping all factor calculations simulated for now. No other code should need to change.

Here are my two files:
[ATTACH: equity_research_system.py]
[ATTACH: equity_dashboard_pro.py]

Let's start with testing the BQL connection and then replacing get_universe().
```

---

## Additional Notes

### Design Philosophy
- **Institutional grade:** Clean, professional, no consumer-grade rounded corners
- **Explainability first:** Every signal has supporting detail
- **Performance:** Lazy updates, efficient re-rendering
- **Extensibility:** Easy to add new factors, tabs, charts

### Why This Approach Works
1. **Separation of concerns:** Data logic isolated from UI
2. **BQL integration points:** Clear, documented, easy to swap
3. **Incremental migration:** Each phase standalone, testable
4. **Backward compatibility:** Dashboard works throughout migration

### Success Metrics
- Dashboard loads in < 5 seconds with real data
- All charts update in < 1 second on stock selection
- IC metrics show real predictive power
- PMs can run full factor rotation analysis in 2 minutes

---

## Contact & Maintenance

**Last Updated:** February 14, 2026
**Status:** Ready for BQL integration
**Next Review:** After Phase 1 completion

---

**End of Project Summary**
