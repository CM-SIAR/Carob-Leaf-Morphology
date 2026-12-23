# Assessing Sexual Dimorphism in Leaf Morphology of Carob Tree (*Ceratonia siliqua* L.) Using Quantitative Analysis and Machine Learning

This repository provides the leaf-scan images, curated quantitative morphological data, and analytical code associated with the revision of the manuscript for *Trees*.

## Dataset

All trees used in the morphological analyses originate from the Ourika conservation collection, Morocco. After removing repeated-tree sampling records and excluding unsuitable leaves, the analytical dataset comprises 948 usable leaves from 172 distinct adult trees.

| Sex | Leaves | Distinct trees |
| --- | ---: | ---: |
| Male | 492 | 87 |
| Female | 456 | 85 |
| Total | 948 | 172 |

Each tree has 3–7 usable leaves (target: 6). The Excel files contain 11 morphological predictors, Tree_ID, and Sex (M/F). All length and width measurements are in mm; ratios are dimensionless, leaflet number is a count and leaf parity is binary (0 = even-pinnate, 1 = odd-pinnate).

- `male_file.xlsx`, `female_file.xlsx`: final curated quantitative measurements.
- `Male-scans/`, `Female-scans/`: leaf scan images. The image collection and spreadsheet rows should not be assumed to be in one-to-one correspondence without an explicit image-to-record mapping.

| Excel column | Meaning |
| --- | --- |
| Leaf_length | Leaf length |
| Blade_width | Blade width |
| Blade_length | Blade length |
| Petiole_length | Petiole length |
| Petiole_width | Petiole width |
| Leaflet_length | Mean leaflet length |
| Leaflet_width | Mean leaflet width |
| Leaflet_length_width_ratio | Leaflet length-to-width ratio |
| Number_of_leaflets | Number of leaflets |
| Internode_length | Mean internode length |
| Leaf_parity | Even/odd-pinnate (0/1) |
| Tree_ID | Distinct tree identifier (grouping only) |
| Sex | M or F |

The final workbooks incorporate four verified transcription corrections relative to the earlier repository data (blade length for M10, petiole length for M38, leaf length for F12 and leaf parity for F09). The leaf and tree counts and identifiers are unchanged.

Tree-level predictors comprise the mean and sample standard deviation of each of the eleven descriptors (22 features).

## Reproduce the revised analyses

Use the final Excel files, not earlier versions. Original notebooks, including their historical outputs, are retained for transparency and should not be used as the final reported results; the following revised notebooks supersede their corresponding original analyses.

| Notebook | Purpose |
| --- | --- |
| Baseline_Experiment_Data_Quality_Audit.ipynb | Non-destructive data-quality screening; flags require verification against original records |
| Baseline_Experiment_Correlation_and_Distribution_Analysis.ipynb | Descriptive statistics, correlations, boxplots |
| Baseline_Experiment_Unified_Classification_Analysis.ipynb | Identical stratified tree-based five-fold cross-validation, performance metrics, paired comparisons |
| Baseline_Experiment_Sampling_Sensitivity_Analysis.ipynb | 100 three-leaf subsampling repetitions, count-only diagnostic, RF importance |
| Baseline_Experiment_Tree_Trait_Sex_Comparisons.ipynb | 19,999 permutations within leaf-count strata, 22 comparisons and Holm correction |
| Baseline_Experiment_PCA_Analysis.ipynb | Leaf- and tree-level PCA, explained variance and loadings |
| Baseline_Experiment_Morphological_Clustering_Analysis.ipynb | K-means, k=2–10, inertia, silhouette, ARI, AMI and cluster composition |

Install dependencies with `python -m pip install -r requirements.txt`. Place notebooks and the two spreadsheets in the same working directory. Start Jupyter and run the revised notebooks from top to bottom. The sampling sensitivity notebook takes longer than the other analyses. The audit notebook reports data-quality flags, rather than automatically changing data.

The correlation and distribution notebook retains the earlier export filenames (Fig4–Fig6); these correspond to Figs. 3–5 in the current revision. The paired-comparison figure script accepts a ZIP archive of the `unified_results/` directory produced by the classification notebook. Create the archive with `python -m zipfile -c unified_results.zip unified_results`, then run `python plot_Fig7_paired_comparison.py unified_results.zip`. Its output filename follows the earlier figure numbering; this is Fig. 6 in the revised manuscript.

Quick reproducibility checks (reported after verified corrections): 948 leaves, 172 trees; highest mean tree-level classification accuracy 56.32% (RF); count-only accuracy 58.15%; cumulative PC1–PC2 variance 61.06% at the leaf level and 44.71% at the tree level; K-means k=2 cluster sizes 66 and 106. The analyses are exploratory; the results do not establish reliable sex determination from the measured leaf traits.

## Authors and acknowledgement

Abdellah Bencheikh, Chouaib Moujahdi, Zakaria Mohammadi, Ouafae Benkhnigue and Jalal El Oualidi.

Scientific Institute, Mohammed V University in Rabat, Morocco.

The first author gratefully acknowledges financial support from the National Centre for Scientific and Technical Research (CNRST), Morocco, through the PhD-Associate Scholarship (PASS) program.
