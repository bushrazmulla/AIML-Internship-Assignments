# ============================================================
#  Assignment  : Build Your First Dataset
#  Date        : 03/03/2026
#  Description : Create a dataset (study hours vs marks),
#                identify features & labels, and predict
#                the relationship using Linear Regression
# ============================================================

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

# ── Helpers ──────────────────────────────────────────────────

def banner(text):
    print("\n" + "=" * 62)
    print(f"  {text}")
    print("=" * 62)

def section(title):
    print(f"\n  ── {title}")
    print(f"  {'─' * 55}")

# ════════════════════════════════════════════════════════════
#  STEP 1 — BUILD THE DATASET
# ════════════════════════════════════════════════════════════

banner("Step 1 — Build the Dataset  📋")

# Manually created dataset: 25 students
# Each row = one student
# Feature  (X) : daily_study_hours  → what we use to predict
# Label    (y) : marks_out_of_100   → what we want to predict

data = {
    "student_id"        : list(range(1, 26)),
    "student_name"      : [
        "Aarav", "Priya", "Rohan", "Sneha", "Karan",
        "Meera", "Dev",   "Ananya","Ishaan","Nisha",
        "Arjun", "Riya",  "Vikram","Pooja", "Rahul",
        "Simran","Aditya","Kavya", "Harsh", "Divya",
        "Nikhil","Tanya", "Siddharth","Aisha","Pranav"
    ],
    "daily_study_hours" : [1.0, 1.5, 2.0, 2.0, 2.5,
                           2.5, 3.0, 3.0, 3.5, 3.5,
                           4.0, 4.0, 4.5, 4.5, 5.0,
                           5.0, 5.5, 5.5, 6.0, 6.0,
                           6.5, 7.0, 7.0, 7.5, 8.0],
    "marks_out_of_100"  : [35, 40, 42, 45, 50,
                           48, 55, 58, 60, 62,
                           63, 66, 68, 70, 73,
                           75, 78, 80, 82, 84,
                           86, 88, 90, 93, 95],
}

df = pd.DataFrame(data)

print(f"\n  Dataset created: {len(df)} student records")
print(f"\n  {'ID':<5} {'Name':<12} {'Study Hours':>12} {'Marks':>8}")
print(f"  {'─'*5} {'─'*12} {'─'*12} {'─'*8}")
for _, row in df.iterrows():
    print(f"  {int(row.student_id):<5} {row.student_name:<12}"
          f"  {row.daily_study_hours:>10.1f}h  {int(row.marks_out_of_100):>7}")

# ════════════════════════════════════════════════════════════
#  STEP 2 — IDENTIFY FEATURES & LABELS
# ════════════════════════════════════════════════════════════

banner("Step 2 — Features & Labels  🏷️")

X = df[["daily_study_hours"]]    # Feature  matrix (2D)
y = df["marks_out_of_100"]       # Label    vector (1D)

print(f"""
  FEATURE  (X)  →  daily_study_hours
  ────────────────────────────────────────────────────────
  Definition : The number of hours a student studies per day
  Type       : Continuous numerical (float)
  Range      : {X.values.min():.1f} – {X.values.max():.1f} hours
  Role       : Independent variable — this is the input to the model

  LABEL  (y)   →  marks_out_of_100
  ────────────────────────────────────────────────────────
  Definition : The final exam marks scored by the student
  Type       : Continuous numerical (integer 0–100)
  Range      : {int(y.min())} – {int(y.max())}
  Role       : Dependent variable — this is what we want to PREDICT

  WHY this relationship makes sense:
  More study hours  →  better preparation  →  higher marks.
  This is a classic supervised learning regression problem.
""")

# Basic statistics
section("Dataset Statistics")
print(f"\n  {'Metric':<22} {'Study Hours':>14} {'Marks':>10}")
print(f"  {'─'*22} {'─'*14} {'─'*10}")
stats = df[["daily_study_hours", "marks_out_of_100"]].describe()
for stat in ["mean", "std", "min", "25%", "50%", "75%", "max"]:
    h = stats.loc[stat, "daily_study_hours"]
    m = stats.loc[stat, "marks_out_of_100"]
    print(f"  {stat:<22} {h:>14.2f} {m:>10.2f}")

corr = df["daily_study_hours"].corr(df["marks_out_of_100"])
print(f"\n  Pearson Correlation (r) : {corr:.4f}")
print(f"  Interpretation          : Very strong positive linear relationship")

# ════════════════════════════════════════════════════════════
#  STEP 3 — SPLIT DATA (TRAIN / TEST)
# ════════════════════════════════════════════════════════════

banner("Step 3 — Train / Test Split  ✂️")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"""
  Total samples  : {len(df)}
  Training set   : {len(X_train)} samples  (80%)
  Test set       : {len(X_test)}  samples  (20%)

  Training on 80% lets the model learn the pattern.
  Testing on unseen 20% checks how well it generalises.
""")

# ════════════════════════════════════════════════════════════
#  STEP 4 — TRAIN THE MODEL
# ════════════════════════════════════════════════════════════

banner("Step 4 — Train Linear Regression Model  🤖")

model = LinearRegression()
model.fit(X_train, y_train)

slope     = model.coef_[0]
intercept = model.intercept_

print(f"""
  Model           : Linear Regression  (y = mx + b)

  Learned equation:
    Marks  =  {slope:.2f}  ×  study_hours  +  ({intercept:.2f})
    Marks  =  {slope:.2f}h  +  {intercept:.2f}

  Interpretation:
    For every 1 additional hour of study per day,
    a student scores approximately {slope:.1f} more marks.
    The intercept ({intercept:.1f}) is the predicted marks
    for 0 study hours (baseline).
""")

# ════════════════════════════════════════════════════════════
#  STEP 5 — EVALUATE THE MODEL
# ════════════════════════════════════════════════════════════

banner("Step 5 — Model Evaluation  📊")

y_pred_test  = model.predict(X_test)
y_pred_train = model.predict(X_train)

r2_train = r2_score(y_train, y_pred_train)
r2_test  = r2_score(y_test,  y_pred_test)
mae      = mean_absolute_error(y_test, y_pred_test)

print(f"""
  {'Metric':<30} {'Train':>10} {'Test':>10}
  {'─'*30} {'─'*10} {'─'*10}
  {'R² Score (accuracy)':<30} {r2_train:>10.4f} {r2_test:>10.4f}
  {'Mean Absolute Error (MAE)':<30} {'—':>10} {mae:>10.2f}

  R² = {r2_test:.4f} means the model explains {r2_test*100:.1f}% of the
  variance in marks using study hours alone.

  MAE = {mae:.2f} means predictions are off by ±{mae:.1f} marks on average.
""")

# ════════════════════════════════════════════════════════════
#  STEP 6 — MAKE PREDICTIONS
# ════════════════════════════════════════════════════════════

banner("Step 6 — Make Predictions  🔮")

section("Predictions vs Actual (Test Set)")
print(f"\n  {'Student':<12} {'Study Hours':>12} {'Actual Marks':>14} {'Predicted':>12} {'Error':>8}")
print(f"  {'─'*12} {'─'*12} {'─'*14} {'─'*12} {'─'*8}")

test_df = X_test.copy()
test_df["actual"]    = y_test.values
test_df["predicted"] = y_pred_test.round(1)
test_df["error"]     = (test_df["predicted"] - test_df["actual"]).round(1)

for idx, row in test_df.iterrows():
    name = df.loc[idx, "student_name"]
    print(f"  {name:<12} {row.daily_study_hours:>12.1f}h"
          f"  {int(row.actual):>14}  {row.predicted:>12.1f}  {row.error:>+8.1f}")

section("Custom Predictions")
custom_hours = [2.0, 4.0, 5.5, 7.0, 9.0]
print(f"\n  {'Study Hours':<14} {'Predicted Marks':>16} {'Grade':>8}")
print(f"  {'─'*14} {'─'*16} {'─'*8}")
for h in custom_hours:
    pred = model.predict(pd.DataFrame({"daily_study_hours": [h]}))[0]
    pred = max(0, min(100, pred))          # clamp to valid range
    grade = ("A+" if pred>=90 else "A" if pred>=80 else
             "B"  if pred>=70 else "C" if pred>=60 else
             "D"  if pred>=50 else "F")
    print(f"  {h:<14.1f} {pred:>16.1f}          {grade:>8}")

# ════════════════════════════════════════════════════════════
#  STEP 7 — SAVE PLOTS
# ════════════════════════════════════════════════════════════

banner("Step 7 — Saving Charts  📈")

plt.rcParams.update({
    'font.family'      : 'DejaVu Sans',
    'axes.spines.top'  : False,
    'axes.spines.right': False,
    'axes.facecolor'   : '#F8FAFC',
    'figure.facecolor' : '#FFFFFF',
    'axes.grid'        : True,
    'grid.color'       : '#E2E8F0',
    'grid.linewidth'   : 0.7,
    'axes.labelcolor'  : '#1E293B',
    'xtick.color'      : '#64748B',
    'ytick.color'      : '#64748B',
})

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# — Chart 1: Scatter + Regression Line ——————————————————
ax = axes[0]
hours_range = np.linspace(0.5, 9, 100).reshape(-1, 1)
marks_line  = model.predict(hours_range)

ax.scatter(X_train, y_train, color='#2563EB', alpha=0.8,
           s=70, zorder=3, label='Training data')
ax.scatter(X_test,  y_test,  color='#EA580C', alpha=0.9,
           s=80, marker='D', zorder=4, label='Test data')
ax.plot(hours_range, marks_line, color='#16A34A', linewidth=2.5,
        zorder=2, label=f'Regression line  (R²={r2_test:.3f})')
ax.fill_between(hours_range.flatten(),
                marks_line - mae, marks_line + mae,
                color='#16A34A', alpha=0.08, label=f'±MAE band ({mae:.1f})')

ax.set_xlabel('Daily Study Hours', fontsize=11)
ax.set_ylabel('Marks (out of 100)', fontsize=11)
ax.set_title('Study Hours vs Marks\n(Linear Regression)',
             fontsize=13, fontweight='bold', color='#1E293B', loc='left')
ax.legend(fontsize=9, frameon=False, labelcolor='#64748B')
ax.set_xlim(0, 9.5); ax.set_ylim(20, 105)

# Equation annotation
eq_text = f"Marks = {slope:.1f} × Hours + {intercept:.1f}"
ax.annotate(eq_text, xy=(5.5, 55), fontsize=9, color='#16A34A',
            bbox=dict(boxstyle='round,pad=0.4', fc='#F0FDF4', ec='#16A34A', alpha=0.8))

# — Chart 2: Actual vs Predicted ————————————————————————
ax2 = axes[1]
all_pred   = model.predict(X)
ax2.scatter(y, all_pred, color='#7C3AED', alpha=0.75, s=65, zorder=3)
perfect_line = [y.min(), y.max()]
ax2.plot(perfect_line, perfect_line, color='#DB2777', linewidth=2,
         linestyle='--', zorder=2, label='Perfect prediction')

ax2.set_xlabel('Actual Marks', fontsize=11)
ax2.set_ylabel('Predicted Marks', fontsize=11)
ax2.set_title('Actual vs Predicted Marks\n(Closer to line = better)',
              fontsize=13, fontweight='bold', color='#1E293B', loc='left')
ax2.legend(fontsize=9, frameon=False, labelcolor='#64748B')
ax2.set_xlim(30, 100); ax2.set_ylim(30, 100)

plt.tight_layout(pad=2.5)
plt.savefig('dataset_charts.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n  ✓  dataset_charts.png  saved in current folder")

# ════════════════════════════════════════════════════════════
#  STEP 8 — SAVE DATASET AS CSV
# ════════════════════════════════════════════════════════════

df["predicted_marks"] = model.predict(X).round(1)
df.to_csv("study_marks_dataset.csv", index=False)
print("  ✓  study_marks_dataset.csv  saved in current folder")

# ════════════════════════════════════════════════════════════
#  SUMMARY
# ════════════════════════════════════════════════════════════

banner("Summary  ✅")
print(f"""
  Dataset         : 25 student records  (manually created)
  Feature (X)     : daily_study_hours  (independent variable)
  Label   (y)     : marks_out_of_100   (dependent variable)
  Algorithm       : Linear Regression  (sklearn)
  Train/Test      : 80% / 20% split

  Best fit line   : Marks = {slope:.2f} × Hours + {intercept:.2f}
  R² Score        : {r2_test:.4f}  ({r2_test*100:.1f}% variance explained)
  MAE             : {mae:.2f} marks  (avg prediction error)

  Conclusion      : Study hours is a strong predictor of exam
                    marks. Every extra hour adds ~{slope:.0f} marks.
                    The model is ready to predict any new student!
""")
