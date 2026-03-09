# Waterflood Performance Optimization with Machine Learning

**Author:** Destiny Otto  
**Domain:** Reservoir Engineering, Waterflood Analytics, Applied Machine Learning

This repository delivers an end-to-end workflow for evaluating injector-producer pair performance in waterflood operations using a synthetic, field-scale dataset. The notebook combines reservoir-engineering logic with machine learning to move from raw well data to actionable performance classes and uncertainty-aware predictions.

## Project Snapshot

- **Scope:** 6 large-scale synthetic oil fields, 2,982 injector-producer records.
- **Goal:** Classify pair effectiveness in the first 5 years of waterflooding.
- **Engineering focus:** Displacement quality, pressure support behavior, sweep and watercut response.
- **ML focus:** Feature preparation, imbalance handling (SMOTE), PCA, SVC/RF modeling, diagnostic evaluation.
- **Best model in current run:** Tuned SVC at ~80.31% test accuracy.

## Why This Workflow Matters for Reservoir Engineers

Waterflood performance is controlled by coupled effects: injectivity, producer response, connectivity, reservoir heterogeneity, and water breakthrough behavior. Manual screening can miss interaction effects across hundreds to thousands of well pairs. This workflow formalizes those interactions into engineered labels, then uses supervised models to rank pair quality consistently and at scale.

The output is not just a class label. It includes probability distributions that support risk-informed decisions such as candidate prioritization, surveillance targeting, and escalation to detailed simulation studies.

## Dataset (Synthetic)

The dataset used in this project is **synthetic** and intended for methodology development and demonstration.

- **Expected file name:** `synthetic_injection_well_data.csv`
- **Expected location:** repository root
- **Observed dataset size in notebook run:** `2982 x 28`

### Feature Groups

| Group | Example Columns | Reservoir Meaning |
|---|---|---|
| Injection & Injectivity | `inj_rate_year1`, `inj_rate_year2_5`, `injectivity_index_year1` | Strength and sustainability of injection support |
| Production & Productivity | `prod_rate_year1`, `prod_rate_year2_5`, `productivity_index_year2_5` | Producer response and deliverability over time |
| Static/Geologic | `permeability`, `porosity`, `formation_thickness`, `geological_facies` | Storage-flow capacity and heterogeneity controls |
| Pressure/Fluid | `reservoir_pressure`, `reservoir_temperature`, `oil_viscosity` | Mobility behavior and flood effectiveness |
| Connectivity & Geometry | `distance_to_nearest_producer`, `correlation_factor`, `fracture_density` | Communication pathways and sweep geometry |
| Flood Response | `watercut_before_inj`, `watercut_year1`, `watercut_year2_5`, `estimated_sweep_efficiency` | Displacement quality and water handling impact |

## Technical Workflow

1. **Data profiling and quality control**
   - Generated a full profiling report (`ydata-profiling`).
   - Assessed missingness and cleaned critical nulls.
   - Applied KNN imputation on scaled numerical features.

2. **Feature preparation**
   - One-hot encoded geological facies.
   - Prepared model-ready table without imposing fake ordinal structure on categorical rock types.

3. **Reservoir-aware label engineering**
   - Computed **Pair-Performance Index (PPI)** from production/injection response and connectivity.
   - Computed **Watercut Index (WCI)** to reflect displacement quality over time.
   - Combined `PPI + WCI + estimated_sweep_efficiency` into four operational classes:
     - `Highly Effective (HE)`
     - `Moderately Effective (ME)`
     - `Low Effectiveness (LE)`
     - `Potentially Detrimental (PD)`

4. **Leakage control and class balancing**
   - Removed target-construction columns from predictors.
   - Applied **SMOTE** to correct severe class imbalance.

5. **Modeling and optimization**
   - Train/test split: 80/20.
   - Feature scaling with `StandardScaler`.
   - Dimensionality reduction with PCA (95% variance retained).
   - Model candidates: Support Vector Classifier (SVC), Random Forest Classifier.
   - Hyperparameter optimization with `GridSearchCV`.

6. **Diagnostics and uncertainty quantification**
   - Classification reports, confusion matrices, multi-class ROC curves.
   - Class probability outputs for confidence-based decision workflows.

## Key Results from Notebook Run

| Metric | Value |
|---|---|
| Original class distribution | PD: 1606, LE: 527, ME: 475, HE: 374 |
| SMOTE-balanced distribution | 1606 samples per class |
| Resampled feature matrix | 6424 rows, 16 predictors |
| Train/Test split | 5139 / 1285 |
| PCA components for 95% variance | 15 |
| CV-suggested PCA components | 16 |
| Baseline SVC accuracy | 57.43% |
| Tuned SVC accuracy | **80.31%** |
| Random Forest accuracy | 75.80% |

### Tuned SVC Best Hyperparameters

`C=10`, `kernel='rbf'`, `gamma=1`, `class_weight=None`

### Example Single-Case Inference

- Predicted encoded class: `1` (maps to `Low Effectiveness (LE)` in this notebook encoding)
- Probability vector: `[0.2249, 0.3264, 0.1615, 0.2871]`

This output style supports a practical workflow where engineers can prioritize high-confidence candidates and flag ambiguous cases for deeper subsurface review.

## Repository Structure

```text
.
├── Notebook5 - Waterflood optimisation.ipynb
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
└── scripts/
    └── validate_dataset.py
```

## Quick Start

1. Create and activate an environment.
2. Install dependencies.
3. Place the synthetic CSV in the repository root.
4. Validate dataset schema.
5. Open and run the notebook.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/validate_dataset.py --csv synthetic_injection_well_data.csv
jupyter notebook "Notebook5 - Waterflood optimisation.ipynb"
```

## Reproducibility Notes

- Random states are set in core modeling steps (`SMOTE`, train/test split, SVC/RF).
- Notebook outputs in this repo reflect one executed run; reruns can show minor metric shifts if upstream data changes.
- The dataset is synthetic, so this repo is suitable for open technical sharing and method transfer.

## License

This project is open-sourced under the **MIT License**. See [LICENSE](LICENSE).

## Credit

All technical work and project ownership are credited to **Destiny Otto**.

