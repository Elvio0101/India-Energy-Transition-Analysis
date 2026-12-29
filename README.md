# India Energy Transition Analysis: Coal, Solar and Storage

Term paper by Sujan Ram Tabjul, STREAM programme, Hochschule Magdeburg-Stendal (September 2026).

**Research question:** How far can solar power and energy storage replace coal in India's power system, and which resource constraints limit this substitution?

## Key findings

- Non-fossil sources made up 54% of installed capacity in June 2026, but coal still produced roughly 70% of electricity in 2025-26.
- About 102 GWh of storage was tendered during 2025, while only 758.4 MWh had been commissioned in total by the end of 2025.
- The main constraints are grid flexibility, finance, transmission, manufacturing dependence, environmental governance and regional inequality.

![Installed capacity](chart_capacity.png)

![Storage delivered vs required](chart_storage.png)

## Contents

| Path | What it holds |
|---|---|
| [`paper.md`](paper.md) | The full paper |
| `*.csv` | Figures from the paper as data files |
| `make_charts.py` | Redraws the two charts above |
| `*.png` | Charts and the paper's figures |

## Run the charts

```bash
pip install -r requirements.txt
python make_charts.py
```

## Sources and reuse

Full references are at the end of the paper. Two figures come from other authors, under Creative Commons Attribution 4.0:

- `image5.png`: Barbhaya et al. (2022), https://doi.org/10.1088/1748-9326/ac91e3
- `image6.png`: Pai et al. (2020), Figure 2

The CSV files summarise numbers from the sources cited in the paper.
