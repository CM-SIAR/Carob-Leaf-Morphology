# Assessing Sexual Dimorphism in Leaf Morphology of Carob Tree (*Ceratonia siliqua* L.) Using Quantitative Analysis and Machine Learning

## Overview

This repository provides the leaf scan images, curated quantitative morphological dataset, and experimental source code associated with the revised manuscript submitted to *Trees – Structure and Function*.

The study evaluates whether eleven quantitative leaf morphological descriptors can discriminate between male and female adult carob trees (*Ceratonia siliqua* L.). It combines supervised machine learning, descriptive statistics, correlation analysis, feature importance, principal component analysis (PCA), and unsupervised clustering at complementary analytical levels.

The findings indicate that conventional leaf morphological descriptors alone provide limited information for reliable sex determination. Tree-level aggregation yields modest numerical improvements for some classifiers, but the exploratory paired comparisons do not establish a statistically significant improvement. Sensitivity to the number of sampled leaves highlights the need for caution when interpreting within-tree morphological variability.

## Dataset

The curated morphological dataset contains 948 usable leaves from 172 distinct adult trees sampled at the Ourika conservation collection in Morocco. Fourteen repeated-tree sampling records were removed from the 186 initial tree-sampling records. Unusable leaves were excluded, tree identifiers were standardized, and verified transcription errors were corrected.

| Sex | Leaf observations | Distinct trees |
|---|---:|---:|
| Male | 492 | 87 |
| Female | 456 | 85 |
| **Total** | **948** | **172** |

The sampling protocol targeted six leaves per tree, covering three canopy levels and two opposite orientations. The final number of usable leaves ranged from three to seven, with a median of six for both sexes.

### Leaf scan images

- [Male-scans/](Male-scans/): leaf scan images from male trees.
- [Female-scans/](Female-scans/): leaf scan images from female trees.

### Quantitative morphological measurements

- [male_file.xlsx](male_file.xlsx): curated male leaf measurements.
- [female_file.xlsx](female_file.xlsx): curated female leaf measurements.

Each row represents an individual leaf. The 11 quantitative morphological descriptors are accompanied by the tree identifier (`Tree_ID`) and sex label (`Sex`: M for male, F for female). The Excel workbooks, rather than the number of images in the scan folders, define the analytical dataset.

### Morphological descriptors

| Column | Description | Unit or coding |
|---|---|---|
| `Leaf_length` | Leaf length | mm |
| `Blade_width` | Leaf blade width | mm |
| `Blade_length` | Leaf blade length | mm |
| `Petiole_length` | Petiole length | mm |
| `Petiole_width` | Petiole width | mm |
| `Leaflet_length` | Mean leaflet length | mm |
| `Leaflet_width` | Mean leaflet width | mm |
| `Leaflet_length_width_ratio` | Leaflet length-to-width ratio | Dimensionless |
| `Number_of_leaflets` | Number of leaflets | Count |
| `Internode_length` | Mean internode length | mm |
| `Leaf_parity` | Leaflet arrangement | 0 = even-pinnate; 1 = odd-pinnate |

At the leaf level, the eleven descriptors are used directly. At the tree level, their means and standard deviations are computed across the available leaves of each distinct tree, resulting in 22 aggregated predictors. Tree identifiers and sex labels are not included as input predictors.

## Reproducing the revised manuscript

### Recommended notebook execution order

The following notebooks correspond to the revised manuscript. Run them using the final Excel workbooks in the repository root.

| Order | Notebook | Purpose |
|---:|---|---|
| 1 | [Data quality audit](Baseline_Experiment_Data_Quality_Audit.ipynb) | Non-destructive screening of measurement consistency, missing values, duplicates and potential transcription errors. Flags require verification against original records. |
| 2 | [Correlation and distribution analysis](Baseline_Experiment_Correlation_and_Distribution_Analysis.ipynb) | Descriptive statistics at leaf and tree levels; Spearman and point-biserial correlations; sex-specific trait distributions and leaf parity. |
| 3 | [Unified classification analysis](Baseline_Experiment_Unified_Classification_Analysis.ipynb) | Leaf-level and tree-level classification, shared tree-based cross-validation, four performance metrics and paired exact McNemar comparisons. |
| 4 | [Sampling sensitivity analysis](Baseline_Experiment_Sampling_Sensitivity_Analysis.ipynb) | Count-only diagnostic, 100 repetitions of subsampling three leaves per tree, classification sensitivity and Random Forest feature importance stability. |
| 5 | [Tree-level trait comparisons](Baseline_Experiment_Tree_Trait_Sex_Comparisons.ipynb) | Two-sided permutation tests for all 22 tree-level descriptors, restricted within leaf-count strata, with Holm correction. |
| 6 | [Principal component analysis](Baseline_Experiment_PCA_Analysis.ipynb) | Separate PCA at leaf and tree levels, component loadings, explained variance and projections onto the first four components. |
| 7 | [Morphological clustering analysis](Baseline_Experiment_Morphological_Clustering_Analysis.ipynb) | Standardized tree-level K-means analysis for k = 2–10, inertia, silhouette scores, ARI, AMI and cluster composition. |

The original experimental notebooks are retained for transparency. Use the seven notebooks listed above to reproduce the revised analyses. Restart the notebook kernel and run all cells to regenerate results from the current workbooks rather than relying on previously saved notebook outputs.

### Evaluation protocol

- Four classifiers: Random Forest, Support Vector Machine (RBF kernel), Logistic Regression and Gradient Boosting.
- Stratified five-fold cross-validation, with identical tree partitions for leaf-level and tree-level classification (random seed 42).
- All leaves belonging to the same tree are kept together in either training or testing within a fold.
- Feature scaling is fitted on training data only and applied to the corresponding test data.
- Accuracy, precision, recall and F1-score are summarized as mean and standard deviation across folds; female is the positive class.
- Paired comparisons use one out-of-fold prediction per tree for each approach, with leaf predictions aggregated by majority voting. Exact McNemar tests are interpreted as exploratory.
- PCA and K-means are descriptive analyses; sex labels are not used in fitting.

### Requirements

Python 3.11 or a compatible Python version, with the dependencies specified in [requirements.txt](requirements.txt). The manuscript experiments used scikit-learn 1.6.1. NumPy and pandas are also pinned in the requirements file; the remaining dependencies are listed there.

### Installation and execution

```bash
git clone https://github.com/CM-SIAR/Carob-Leaf-Morphology.git
cd Carob-Leaf-Morphology
python -m pip install -r requirements.txt
jupyter notebook
```

1. Open the notebooks from the repository root, alongside the two Excel workbooks.
2. Select the correct Python kernel and execute each notebook using **Restart Kernel and Run All Cells**.
3. Follow the recommended order, particularly running unified classification before the sampling sensitivity analysis, which checks the prior partitions and baseline metrics when available.
4. Allow sufficient time for the full 100-repetition sensitivity analysis.

### Generated outputs

| Analysis | Output location |
|---|---|
| Data quality audit | `data_quality_audit_results/` |
| Descriptive statistics and correlations | CSV and PDF files in the repository root |
| Unified classification and paired tests | `unified_results/` |
| Sampling sensitivity and feature importance | `sampling_sensitivity_results/` |
| Tree-level trait comparisons | [tree_trait_sex_comparisons.csv](tree_trait_sex_comparisons.csv) (regenerated by the corresponding notebook) |
| PCA | `pca_results/` |
| K-means clustering | `clustering_results/` |

The combined model-comparison figure can be generated using [plot_Fig7_paired_comparison.py](plot_Fig7_paired_comparison.py). After running the unified classification notebook, archive its output directory and run:

```bash
python -m zipfile -c unified_results.zip unified_results
python plot_Fig7_paired_comparison.py unified_results.zip
```

The script produces `Fig7_paired_comparison.pdf`.

**Note on figure numbering:** Some historical filenames retain the numbering used during the revision process. In the final revised manuscript, `Fig4_feature_correlation.pdf`, `Fig5_feature_sex_correlation.pdf`, and `Fig6_feature_distributions.pdf` correspond to Figures 3, 4 and 5, respectively; `Fig7_paired_comparison.pdf` corresponds to Figure 6. The sampling feature importance plot corresponds to Figure 7, and the sampling model sensitivity plot to Figure 8.

## Interpretation and scope

The analyses concern adult carob trees from one conservation collection. They do not establish a reliable method for early sex identification or demonstrate the absence of sexual dimorphism in other traits, populations or developmental stages. The results provide a reproducible baseline for future studies integrating morphological, physiological, imaging and molecular information.

## Authors

- Abdellah Bencheikh
- Chouaib Moujahdi
- Zakaria Mohammadi
- Ouafae Benkhnigue
- Jalal El Oualidi

Scientific Institute, Mohammed V University in Rabat, Morocco.

## Citation

If using the datasets or analytical code, please cite the associated manuscript:

Bencheikh, A., Moujahdi, C., Mohammadi, Z., Benkhnigue, O., and El Oualidi, J. *Assessing Sexual Dimorphism in Leaf Morphology of Carob Tree (Ceratonia siliqua L.) Using Quantitative Analysis and Machine Learning*. Manuscript submitted to *Trees – Structure and Function*.

Repository: https://github.com/CM-SIAR/Carob-Leaf-Morphology

The final publication details and DOI will be added when available.

## Acknowledgements

The first author gratefully acknowledges the financial support provided by the National Centre for Scientific and Technical Research (CNRST), Morocco, through the PhD-Associate Scholarship (PASS) program.
