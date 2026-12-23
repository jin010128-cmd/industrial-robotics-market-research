# China & South Korea Industrial Robotics Market Intelligence
**Jin Ting · Version 2.0 · 24 December 2026**

Independent market study of industrial robot demand in China and South Korea, built from public sources (IFR, KIET, NBS, KOTRA, vendor documentation), with scenario forecasts, an opportunity screen, cell-level payback economics and a primary research plan.

## Decision in brief
China is a scale and incremental-demand market, while Korea warrants a different installed-base and high-value process research approach. China recorded approximately 354k new installations in 2025, Korea 30k. The most recent comparable density release places Korea at 1,066 and China at 193 robots per 10,000 manufacturing employees; do not compare with older publication vintages without restatement.

The three largest Chinese customer industries account for 71.8% of units. Electronics has scale; metal/machinery and automotive contributed most of the incremental volume. Korea's KIET research adds sector and application evidence: broad electronics robot sales declined over the longer period while cleanroom applications show growth. Replacement, service and qualification-led opportunities need primary validation.

## Read first
[Ten-page English market intelligence report](report/China_Korea_Industrial_Robotics_Market_Intelligence_V2.pdf)

![Market and forecast scenarios](charts/dual_scenario.png)
![Application screening](charts/opportunity.png)

## Data and analysis
| File | Purpose |
|---|---|
| data/market_data.csv | 39 original public-source observations, with year, units, source and notes |
| data/source_register.csv | 21 source records, including updated KIET and vendor evidence |
| data/korea_evidence.csv | 13 supplemental Korean observations (actuals, reported growth or conditional projections explicitly labeled) |
| data/installations.csv | Historical rounded installation series |
| data/sector_calculations.csv | China customer-industry shares and increments |
| data/scenario_build.csv | Two-country three-case annual installation scenarios 2025–29 |
| data/opportunity_screen.csv | Six application hypotheses, explicit scores, source IDs, alternative weights and validation tests |
| data/cell_economics.csv | Illustrative cell-level payback economics; not market pricing or observed returns |
| research/Expert_Interview_Guide.md | Proposed primary interview protocol, not actual interview evidence |
| research/Interview_Capture_Template.csv | Blank research capture template |
| research/Decision_Validation_Plan.csv | Hypothesis-to-evidence-to-decision plan |

CSV files can be opened in Excel. Scenario and other calculation logic is reproducible with Python, rather than embedded workbook formulas.

## Reproduce
Python 3.10+:
```bash
pip install -r requirements.txt
python analysis/analyze_v1.py
python analysis/expand.py
python report/build_report.py
```
The PDF builder uses reportlab with DejaVu Sans fonts (path set in `report/build_report.py`). The analysis scripts rebuild charts and calculated tables. Sources are manually transcribed; this is not automated live data collection. External source register retains the original URLs and reporting vintages.

## Source and assumptions
Core: IFR World Robotics 2026 (S05, S07, S08); KIET's December 2026 Korean industry analysis (S19). Vendor catalogs/product pages support positioning only. Installation, operational stock, production, trade flows and revenue are separate metrics. Korea's base scenario is a smooth calibration to the 32k 2029 projection reported by KIET, not official annual forecasts. China base uses the midpoint of IFR's 5–10% outlook; other case inputs labeled. Opportunity weights are heuristic, not quantitative market estimates. Cell economics are explicitly illustrative and not verified supplier quotes. Primary interviews are proposed in `research/`, not yet conducted.
