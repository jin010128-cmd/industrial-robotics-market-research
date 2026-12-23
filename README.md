# China and South Korea Industrial Robot Markets

Market briefing on industrial robot demand in China and South Korea, 2021–2025, with an outlook to 2029: installations, robot density, customer industries and supplier mix. Based on public sources in English, Chinese and Korean.

**Report:** [China_South_Korea_Industrial_Robotics_Market_EN.pdf](report/China_South_Korea_Industrial_Robotics_Market_EN.pdf) (6 pages)

## Key findings

| | China | South Korea |
| --- | --- | --- |
| Installations, 2025 | 354,000 (+20%), 59% of world total | 30,000 (−1%), fourth-largest market |
| 2021–25 growth (CAGR) | +7.2% a year | −0.9% a year |
| Robot density, 2025 | 193 per 10,000 employees | 1,066 per 10,000 employees |

- **China is where the volume is.** Its 2025 increase alone (about 59,000 units) was roughly twice Korea's whole market.
- **China's growth was narrow.** Electronics, automotive and metal & machinery took 72% of 2025 installations and all of the net increase; other industries were flat in aggregate and volatile (food & beverage −37%, textiles −92%).
- **Korea is a mature, high-density market.** Installations have moved sideways at about 31,000 a year since 2019; demand depends on replacement, upgrades and new automotive programmes.
- **Localisation in China has paused, not reversed.** Chinese suppliers held 55% in 2025 (57% in 2024), while foreign suppliers grew faster (+27% vs +15%). Chinese brands supplied 85% of metal & machinery installations in 2024 but 59% in electronics.
- **Outlook.** IFR's 5–10% annual growth range puts China at 430,000–520,000 installations a year by 2029.

![Installations](charts/installations.png)
![Robot density](charts/density.png)
![China customer industries](charts/sectors.png)
![Supplier mix](charts/suppliers.png)
![China outlook](charts/scenario.png)

## Files

| File | Content |
| --- | --- |
| `report/` | Six-page English briefing |
| `data/Industrial_Robotics_Market_Data.xlsx` | Source data, linked calculations, supplier table and source register |
| `data/research_data.json` | All observations with source IDs (input to the script) |
| `data/*.csv` | Observations, derived tables and source register exported by the script |
| `analysis/analyze.py` | Checks the data, computes all derived figures and rebuilds the charts |

## Reproduce

```bash
pip install -r requirements.txt
python analysis/analyze.py
```

The script checks for duplicate observations and unknown source IDs, then recomputes the growth rates, shares, supplier split and 2029 scenarios and redraws the five charts.

## Method notes

- Installations (IFR) are the main measure for comparing the two markets. Production (China NBS) and Korea's broader robotics industry revenue measure different things and are not mixed with installations.
- Robot density is compared only within one IFR release, because China's employment base changed between releases.
- 2024–25 IFR figures are rounded; derived values are shown only to the precision the inputs support. Missing data, such as Korean installations by industry, is left blank rather than estimated.
- Supplier positioning is taken from company materials. The 2029 range is a scenario based on IFR's growth range, not an independent forecast. No primary interviews were conducted.
