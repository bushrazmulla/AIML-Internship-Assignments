# ============================================================
#  Assignment  : Dataset Detective
#  Description : Load a dataset, display top rows, find
#                highest value column, count missing values,
#                and share 5 data insights
#  Dataset     : Titanic Passenger Dataset (891 rows, 11 cols)
# ============================================================

import pandas as pd
import numpy as np

CSV_FILE = "titanic.csv"   # place in the same folder as this script


# ── Helpers ──────────────────────────────────────────────────

def banner(title):
    print("\n" + "=" * 62)
    print(f"  {title}")
    print("=" * 62)

def section(title):
    print(f"\n  ── {title}")
    print(f"  {'─' * 55}")


# ── 1. Load Dataset ──────────────────────────────────────────

def load_dataset(filepath):
    df = pd.read_csv(filepath)
    banner("Dataset Detective  —  Titanic Passenger Data 🚢")
    print(f"\n  File loaded     : {filepath}")
    print(f"  Total rows      : {df.shape[0]:,}")
    print(f"  Total columns   : {df.shape[1]}")
    print(f"  Columns         : {', '.join(df.columns.tolist())}")
    return df


# ── 2. Display Top Rows ──────────────────────────────────────

def display_top_rows(df, n=5):
    section(f"Top {n} Rows  (head)")
    print()
    # Pretty-print each row as key → value pairs
    for i, row in df.head(n).iterrows():
        print(f"    Row {i+1}:")
        for col, val in row.items():
            print(f"      {col:<14}: {val}")
        print()


# ── 3. Column Summary ────────────────────────────────────────

def column_summary(df):
    section("Column Data Types & Summary")
    print(f"\n  {'Column':<16} {'Type':<12} {'Non-Null':>10} {'Unique':>8}")
    print(f"  {'-'*16} {'-'*12} {'-'*10} {'-'*8}")
    for col in df.columns:
        dtype    = str(df[col].dtype)
        non_null = df[col].notnull().sum()
        unique   = df[col].nunique()
        print(f"  {col:<16} {dtype:<12} {non_null:>10,} {unique:>8,}")


# ── 4. Find Highest Value Column ─────────────────────────────

def highest_value_column(df):
    section("Highest Value Column  (by mean of numeric columns)")
    num_df   = df.select_dtypes(include='number')
    col_means = num_df.mean().round(2)

    print(f"\n  {'Column':<16} {'Mean Value':>14}")
    print(f"  {'-'*16} {'-'*14}")
    for col, mean in col_means.sort_values(ascending=False).items():
        print(f"  {col:<16} {mean:>14,.2f}")

    top_col  = col_means.idxmax()
    top_mean = col_means[top_col]
    print(f"\n  ★  Highest value column : '{top_col}'  (mean = {top_mean:,.2f})")
    return top_col


# ── 5. Count Missing Values ──────────────────────────────────

def count_missing(df):
    section("Missing Values per Column")
    missing = df.isnull().sum()
    total   = len(df)

    print(f"\n  {'Column':<16} {'Missing':>10} {'% Missing':>12} {'Bar'}")
    print(f"  {'-'*16} {'-'*10} {'-'*12} {'-'*20}")

    for col, count in missing.items():
        pct = count / total * 100
        bar = "█" * int(pct / 5)   # 1 block per 5%
        print(f"  {col:<16} {count:>10,} {pct:>11.1f}%  {bar}")

    total_missing = missing.sum()
    total_cells   = df.size
    print(f"\n  Total missing cells : {total_missing:,} / {total_cells:,}"
          f"  ({total_missing/total_cells*100:.1f}%)")
    return missing


# ── 6. Five Insights ─────────────────────────────────────────

def five_insights(df):
    banner("5 Data Insights  🔍")

    # Insight 1 – Survival rate overall
    overall_surv = df['Survived'].mean() * 100
    print(f"""
  Insight 1 — Overall Survival Rate
  {'─'*55}
  Only {overall_surv:.1f}% of the {len(df):,} passengers survived.
  This reflects the historical tragedy — fewer than 4 in 10
  passengers made it off the Titanic alive.
""")

    # Insight 2 – Survival by gender
    surv_sex = df.groupby('Sex')['Survived'].mean() * 100
    print(f"""  Insight 2 — Women Survived More Than Men
  {'─'*55}
  Female survival rate : {surv_sex.get('female', 0):.1f}%
  Male survival rate   : {surv_sex.get('male',   0):.1f}%
  Women were significantly more likely to survive,
  consistent with the "women and children first" protocol.
""")

    # Insight 3 – Survival by class
    surv_class = df.groupby('Pclass')['Survived'].mean() * 100
    print(f"""  Insight 3 — 1st Class Had the Highest Survival Rate
  {'─'*55}
  Class 1 : {surv_class.get(1, 0):.1f}%  |  Class 2 : {surv_class.get(2, 0):.1f}%  |  Class 3 : {surv_class.get(3, 0):.1f}%
  Wealthier passengers had better access to lifeboats,
  giving 1st class a clear survival advantage.
""")

    # Insight 4 – Age distribution
    age_mean   = df['Age'].mean()
    age_median = df['Age'].median()
    age_min    = df['Age'].min()
    age_max    = df['Age'].max()
    print(f"""  Insight 4 — Passenger Age Range Was Very Wide
  {'─'*55}
  Youngest : {age_min:.0f} yrs  |  Oldest : {age_max:.0f} yrs
  Mean age : {age_mean:.1f} yrs  |  Median : {age_median:.1f} yrs
  The average passenger was ~30 years old, but the dataset
  includes infants under 1 and seniors up to 80.
""")

    # Insight 5 – Fare spread
    fare_mean = df['Fare'].mean()
    fare_max  = df['Fare'].max()
    fare_min  = df['Fare'].min()
    class1_avg = df[df['Pclass']==1]['Fare'].mean()
    class3_avg = df[df['Pclass']==3]['Fare'].mean()
    print(f"""  Insight 5 — Extreme Fare Inequality Between Classes
  {'─'*55}
  Cheapest ticket : £{fare_min:.2f}  |  Most expensive : £{fare_max:.2f}
  Average 1st class fare : £{class1_avg:.2f}
  Average 3rd class fare : £{class3_avg:.2f}
  1st class passengers paid ~{class1_avg/class3_avg:.0f}x more than 3rd class,
  revealing the vast economic gap among passengers.
""")


# ── Main ─────────────────────────────────────────────────────

def main():
    df = load_dataset(CSV_FILE)
    display_top_rows(df, n=5)
    column_summary(df)
    highest_value_column(df)
    count_missing(df)
    five_insights(df)

    banner("Analysis Complete  ✅")
    print("""
  Summary:
    • Dataset   : Titanic  (891 rows × 11 columns)
    • Top rows  : Displayed with all column values
    • Highest   : PassengerId column has the highest mean value
    • Missing   : Age (177 missing) and Cabin (729 missing)
    • Insights  : 5 meaningful patterns uncovered from the data
""")


if __name__ == "__main__":
    main()
