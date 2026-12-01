import os
import math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.cluster import KMeans
from sklearn.metrics import r2_score, mean_squared_error, accuracy_score

os.makedirs("results", exist_ok=True)
sns.set_style("whitegrid")

# 1. Load dataset and summary
df = pd.read_csv("xylitol_ml_dataset.csv")
summary_df = pd.read_csv("results_summary.csv")

features = ["strategy", "mu_max", "K_s", "Y_xs", "u"]
X = df[features]
y_reg = df["fraction_consumed"]

# 2. Surrogate models (80/20 split)
X_train, X_test, y_train, y_test = train_test_split(X, y_reg, test_size=0.2, random_state=42)

models = {
    "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42),
    "Linear Regression": LinearRegression(),
    "Neural Network (MLP)": MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=1000, random_state=42),
}

print("--- Surrogate Model Evaluation (80/20 Split) ---")
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    r2 = r2_score(y_test, preds)
    rmse = math.sqrt(mean_squared_error(y_test, preds))
    print(f"{name:22s} | R2: {r2:.4f} | RMSE: {rmse:.4f}")

# 3. Feature ranking
rf_full = RandomForestRegressor(n_estimators=200, random_state=42).fit(X, y_reg)
importances = pd.Series(rf_full.feature_importances_, index=features).sort_values(ascending=False)
print("\n--- Feature Importance Ranking ---")
print(importances.round(4))

# 4. Grid sweep over u (strategy = 3)
u_grid = np.round(np.arange(0.01, 1.00, 0.01), 2)
grid_df = pd.DataFrame({
    "strategy": 3,
    "mu_max": df["mu_max"].mean(),
    "K_s": df["K_s"].mean(),
    "Y_xs": df["Y_xs"].mean(),
    "u": u_grid,
})
grid_df["rf_pred_fraction"] = rf_full.predict(grid_df[features])
best_u_row = grid_df.loc[grid_df["rf_pred_fraction"].idxmax()]
print(f"\nBest RF grid u: {best_u_row['u']:.2f} (mu_set = {0.05 + 0.35 * best_u_row['u']:.4f} 1/h), predicted fraction: {best_u_row['rf_pred_fraction']:.4f}")

# 5. k-Means clustering (k = 3)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(df[["fraction_consumed", "residual_xylose_g"]])
print("\n--- k-Means Cluster Summary (k=3) ---")
print(df.groupby("cluster")[["fraction_consumed", "residual_xylose_g", "u", "strategy"]].agg(["count", "mean"]).round(3))

# 6. Decision tree on good/poor label
tree = DecisionTreeClassifier(max_depth=4, random_state=42).fit(X, df["label"])
acc = accuracy_score(df["label"], tree.predict(X))
print(f"\nDecision Tree (max_depth=4) Accuracy: {acc:.3f}")
print(export_text(tree, feature_names=features))

# 7. Save charts to results/
fig, ax = plt.subplots(figsize=(6.5, 4.2))
bars = ax.bar(summary_df["Strategy"], summary_df["Pct_Xylose_Consumed"], color=["#64748B", "#0284C7", "#0D9488"], width=0.5)
ax.bar_label(bars, fmt="%.1f%%", padding=4, fontweight="bold")
ax.set_ylim(0, 72)
ax.set_ylabel("% Xylose Consumed (T = 24 h)")
ax.set_title("Xylose Consumption by Feeding Strategy")
plt.tight_layout()
plt.savefig("results/xylose_consumption_comparison.png", dpi=180)
plt.close()

fig, ax = plt.subplots(figsize=(7.0, 4.2))
ax.plot(grid_df["u"], grid_df["rf_pred_fraction"], color="#7C3AED", lw=2.2, label="RF Surrogate Prediction")
ax.axvline(best_u_row["u"], color="#0F172A", linestyle="--", lw=1.3, label=f"Peak u = {best_u_row['u']:.2f}")
ax.set_xlabel("Normalized Feed Parameter (u)")
ax.set_ylabel("Predicted Fraction Consumed")
ax.set_title("Strategy 3 (Exponential): RF Surrogate Response Across u")
ax.legend()
plt.tight_layout()
plt.savefig("results/rf_u_response.png", dpi=180)
plt.close()

print("\nSaved charts to results/ folder.")
