"""Is mean alcohol different between Wine Class 0 and Class 1? (Welch's t-test)

Run:  python analysis.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
CSV = HERE / "wine_dataset.csv"
FIG = HERE / "visualizations"
ALPHA = 0.05
SEED = 42


def load_data():
    """Read the CSV; rebuild it from scikit-learn's bundled UCI copy if missing."""
    if not CSV.exists():
        from sklearn.datasets import load_wine
        frame = load_wine(as_frame=True).frame.rename(columns={"target": "wine_class"})
        frame.to_csv(CSV, index=False)
    return pd.read_csv(CSV)


def cohens_d(a, b):
    pooled = np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1))
                     / (len(a) + len(b) - 2))
    return (a.mean() - b.mean()) / pooled


def save(name):
    plt.tight_layout()
    plt.savefig(FIG / name, dpi=150)
    plt.close()


def make_plots(a, b, diff, ci):
    FIG.mkdir(exist_ok=True)
    labels = ["Class 0", "Class 1"]
    colors = ["#8b1e3f", "#d89b2b"]

    bins = np.linspace(min(a.min(), b.min()), max(a.max(), b.max()), 20)
    plt.figure(figsize=(8, 5))
    for x, lab, c in zip((a, b), labels, colors):
        plt.hist(x, bins=bins, alpha=0.65, label=lab, color=c)
        plt.axvline(x.mean(), color=c, linestyle="--")
    plt.title("Distribution of alcohol (dashed lines = means)")
    plt.xlabel("Alcohol")
    plt.ylabel("Number of wines")
    plt.legend()
    save("histogram.png")

    plt.figure(figsize=(7, 5))
    plt.boxplot([a, b], showmeans=True, showfliers=False)
    rng = np.random.default_rng(SEED)
    for i, (x, c) in enumerate(zip((a, b), colors), start=1):
        plt.scatter(rng.normal(i, 0.05, len(x)), x, color=c, alpha=0.6, s=18)
    plt.xticks([1, 2], labels)
    plt.title("Alcohol by wine class")
    plt.ylabel("Alcohol")
    save("boxplot.png")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
    for ax, x, lab in zip(axes, (a, b), labels):
        stats.probplot(x, dist="norm", plot=ax)
        ax.set_title(f"Q-Q plot: {lab}")
    save("qq_plots.png")

    plt.figure(figsize=(8, 3))
    plt.errorbar(diff, 0, xerr=[[diff - ci.low], [ci.high - diff]], fmt="o",
                 capsize=6, color=colors[0])
    plt.axvline(0, color="grey", linestyle="--")
    plt.xlim(-0.2, ci.high + 0.2)
    plt.yticks([])
    plt.title("Mean difference (Class 0 - Class 1) with 95% CI")
    plt.xlabel("Difference in alcohol (dashed line = no difference)")
    save("mean_difference_ci.png")


def main():
    df = load_data()
    a = df.loc[df.wine_class == 0, "alcohol"]
    b = df.loc[df.wine_class == 1, "alcohol"]

    print("DATA CHECKS")
    print(f"Shape: {df.shape}; missing: {df.isna().sum().sum()}; duplicates: {df.duplicated().sum()}")
    print("Class counts:", df.wine_class.value_counts().sort_index().to_dict())

    print("\nDESCRIPTIVE STATISTICS")
    for name, x in (("Class 0", a), ("Class 1", b)):
        q1, med, q3 = x.quantile([0.25, 0.5, 0.75])
        print(f"{name}: n={len(x)} mean={x.mean():.4f} sd={x.std():.4f} var={x.var():.4f} "
              f"min={x.min():.2f} Q1={q1:.3f} median={med:.3f} Q3={q3:.3f} max={x.max():.2f} "
              f"skew={x.skew():.3f} excess_kurtosis={x.kurt():.3f}")

    print("\nASSUMPTION CHECKS")
    for name, x in (("Class 0", a), ("Class 1", b)):
        w, p = stats.shapiro(x)
        print(f"Shapiro-Wilk {name}: W={w:.4f} p={p:.4f}")
    lev = stats.levene(a, b, center="median")
    print(f"Levene (median-centred): F={lev.statistic:.4f} p={lev.pvalue:.4f}")

    res = stats.ttest_ind(a, b, equal_var=False)
    ci = res.confidence_interval(1 - ALPHA)
    diff = a.mean() - b.mean()

    # Independent manual check of the SciPy result
    va, vb = a.var() / len(a), b.var() / len(b)
    se = np.sqrt(va + vb)
    t_manual = diff / se
    df_manual = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    p_manual = 2 * stats.t.sf(abs(t_manual), df_manual)
    assert np.isclose(t_manual, res.statistic)
    assert np.isclose(df_manual, res.df)
    assert np.isclose(p_manual, res.pvalue, atol=0)
    half = stats.t.ppf(1 - ALPHA / 2, df_manual) * se
    assert np.allclose([diff - half, diff + half], [ci.low, ci.high])

    d = cohens_d(a, b)
    g = d * (1 - 3 / (4 * (len(a) + len(b)) - 9))
    rng = np.random.default_rng(SEED)
    boot = [cohens_d(pd.Series(rng.choice(a, len(a))), pd.Series(rng.choice(b, len(b))))
            for _ in range(5000)]
    d_low, d_high = np.percentile(boot, [2.5, 97.5])

    print("\nWELCH'S T-TEST")
    print(f"Mean difference={diff:.4f} SE={se:.4f}")
    print(f"t={res.statistic:.4f} df={res.df:.2f} p={res.pvalue:.3e}")
    print(f"95% CI: [{ci.low:.4f}, {ci.high:.4f}]")
    print(f"Cohen's d={d:.3f} (bootstrap 95% CI {d_low:.2f} to {d_high:.2f}); Hedges' g={g:.3f}")
    print(f"Difference relative to Class 1 mean: {100 * diff / b.mean():.1f}%")
    print("Manual calculation matches SciPy: yes")

    mw = stats.mannwhitneyu(a, b, alternative="two-sided")
    print(f"\nSensitivity check, Mann-Whitney U={mw.statistic:.1f} p={mw.pvalue:.3e}")
    print(f"Share of pairs where Class 0 > Class 1: {mw.statistic / (len(a) * len(b)):.3f}")
    print("Decision:", "Reject H0" if res.pvalue < ALPHA else "Fail to reject H0")

    # Sensitivity check: remove 1.5 x IQR outliers within each class and re-test
    trimmed = []
    for name, x in (("Class 0", a), ("Class 1", b)):
        q1, q3 = x.quantile([0.25, 0.75])
        out = x[(x < q1 - 1.5 * (q3 - q1)) | (x > q3 + 1.5 * (q3 - q1))]
        print(f"IQR outliers in {name}: {sorted(out.tolist())}")
        trimmed.append(x.drop(out.index))
    r2 = stats.ttest_ind(*trimmed, equal_var=False)
    print(f"Without outliers: difference={trimmed[0].mean() - trimmed[1].mean():.4f} "
          f"t={r2.statistic:.3f} p={r2.pvalue:.3e}")

    make_plots(a, b, diff, ci)


if __name__ == "__main__":
    main()
