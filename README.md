# Statistical Analysis: Wine Alcohol Comparison

**Question:** Is mean alcohol different between Wine Class 0 and Wine Class 1?

**Answer:** Yes. 13.74 vs 12.28, Welch's t = 16.71, p < 0.001, Cohen's d = 2.90.

## Files
| File | Purpose |
|---|---|
| `REPORT.md` | Full statistical report |
| `analysis.py` | Analysis code |
| `wine_dataset.csv` | UCI Wine data (178 rows) |
| `visualizations/` | Four graphs |
| `requirements.txt` | Python packages |

## How to run
Python 3.10 or newer:

```bash
pip install -r requirements.txt
python analysis.py
```

Results print to the screen and graphs are saved in `visualizations/`.

In Google Colab, upload `analysis.py` and `wine_dataset.csv`, then run `!python analysis.py`.

## Data source
Aeberhard, S. and Forina, M. (1992). Wine [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5PC7J (CC BY 4.0). Loaded from scikit-learn's bundled copy, with classes relabelled 0, 1, 2.
