<div align="center">

# 🧪 Xylitol Fed-Batch Feed Trajectory Optimization

**Comparative fed-batch simulation and machine learning analysis of constant, linear, and exponential feeding for *Candida tropicalis* under Haldane substrate inhibition.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Simulation-Excel-217346?style=flat-square)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458?style=flat-square&logo=pandas&logoColor=white)

</div>

---

## 📌 Overview

Microbial xylitol production from xylose using *Candida tropicalis* offers a greener alternative to chemical catalytic hydrogenation under mild operating conditions, while avoiding substrate inhibition when feed rate is properly controlled. Using kinetic parameters from **Feng et al. (2024)** (*Scientific Reports*, 14:25928) in a Haldane substrate-inhibition model ($T_{\text{end}} = 24\text{ h}$, 160 Euler steps, $\Delta t = 0.15\text{ h}$, equal total feed volume $V_{\text{feed}} = 1.0\text{ L}$), this project compares **constant**, **linear**, and **exponential** feeding profiles alongside a 300-run simulation dataset and Python machine learning models.


---

## 📄 Project Report

For full details on kinetic modeling, Solver optimization, time-course trajectories, limitations, and references, see the technical report included in this repository:

👉 **[Read the Project Report (`Xylitol_Comparison_Report.pdf`)](./Xylitol_Comparison_Report.pdf)**


---

## 📊 Workflow & Simulation Highlights

* **Haldane Substrate Inhibition Modeling:** Models specific growth rate with substrate inhibition ($\mu = \mu_{\max} S / (K_s + S + S^2 / K_i)$) so high xylose concentrations slow cell growth rather than overestimating uptake.
* **Equal-Volume Strategy Comparison:** Fixes total fed volume at $1.0\text{ L}$ ($V_0 = 1.0\text{ L}$ to $V_{\max} = 2.0\text{ L}$ over $24\text{ h}$) across **Constant**, **Linear** ($F_0 = 0\text{ L/h}$), and **Exponential** ($\mu_{\text{set}} = 0.20\text{ h}^{-1}$) feeding profiles.
* **Machine Learning Surrogate & Classification (`ml_analysis.py`):** Evaluates **Random Forest** ($R^2 = 0.7801$, $\text{RMSE} = 0.0738$), **Linear Regression** ($R^2 = 0.6881$, $\text{RMSE} = 0.0878$), and a **Neural Network** ($R^2 = 0.2045$, $\text{RMSE} = 0.1403$) on a 300-run dataset (`xylitol_ml_dataset.csv`), alongside feature importance ranking, $k$-Means clustering ($k = 3$), and a depth-4 Decision Tree (`0.900` accuracy).

---

## 📈 Strategy Comparison ($T_{\text{end}} = 24\text{ h}$, $K_i = 95\text{ g/L}$)

| Strategy | Final Biomass (g) | Final $X$ (g/L) | Final $S$ (g/L) | Residual Xylose (g) | % Xylose Consumed | Est. Xylitol at 0.65 g/g (g) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Constant** | 7.33 | 3.67 | 128.77 | 257.54 | **19.5%** | 40.6 |
| **Linear ($F_0 = 0$)** | 11.62 | 5.83 | 106.80 | 212.93 | **33.1%** | 68.4 |
| **Exponential ($\mu_{\text{set}} = 0.20\text{ h}^{-1}$)** | 19.48 | 9.81 | 66.65 | 132.31 | **58.1%** | 119.1 |

---

## 🛠️ Tech Stack

| Category | Tools & Libraries |
| :--- | :--- |
| **Language** | Python 3 |
| **Process Simulation** | Microsoft Excel (Euler integration, Solver, charts) |
| **Machine Learning** | Scikit-Learn (Random Forest, Linear Regression, MLP, $k$-Means, Decision Tree) |
| **Data & Visualization** | Pandas, NumPy, Matplotlib, Seaborn, OpenPyXL |

---

## 📂 Repository Structure

```text
Xylitol-FedBatch-Optimization/
├── ml_analysis.py                  # Surrogate modeling, feature ranking, clustering & tree script
├── requirements.txt                # Project dependencies
├── Xylitol_FedBatch_Optimization.xlsx # Excel fed-batch simulation workbook
├── xylitol_ml_dataset.csv          # 300-run simulation dataset
├── results_summary.csv             # Summary metrics across feeding strategies
├── Xylitol_Comparison_Report.pdf   # Technical project report
└── README.md                       # Project documentation
```

---

## 🚀 Getting Started

1. **Clone the repository**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/Xylitol-FedBatch-Optimization.git](https://github.com/YOUR-USERNAME/Xylitol-FedBatch-Optimization.git)
   cd Xylitol-FedBatch-Optimization
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the machine learning & visualization script**
   ```bash
   python ml_analysis.py
   ```

---

## 👩🏽‍🔬 Author

**Meghna Jagadeep**  
B.Tech Biotechnology 
Vellore Institute of Technology (VIT), Vellore  
📫 [Email](mailto:meghnajag24@gmail.com) • [GitHub](https://github.com/YOUR-USERNAME)
