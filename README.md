# Assessing Sexual Dimorphism in Leaf Morphology of Carob Tree (*Ceratonia siliqua* L.) Using Quantitative Analysis and Machine Learning

## Overview

This repository provides the datasets and experimental source code associated with a study investigating the potential of quantitative leaf morphological descriptors for sex determination in adult carob trees (*Ceratonia siliqua* L.).

The study combines statistical analysis, supervised machine learning, dimensionality reduction, and unsupervised clustering to investigate sex-related morphological patterns at both leaf and tree levels.

## Dataset

The curated morphological dataset comprises 948 leaf observations collected from 172 distinct adult carob trees (87 male and 85 female).

| Dataset | Leaves | Trees |
|---|---:|---:|
| Male | 492 | 87 |
| Female | 456 | 85 |
| Total | 948 | 172 |

### Leaf Scan Images

- `Male-scans/`: Leaf scan images from male trees.
- `Female-scans/`: Leaf scan images from female trees.

### Quantitative Morphological Measurements

The morphological measurements obtained using HerbScan are provided in two Excel files:

- `male_file.xlsx`
- `female_file.xlsx`

Each observation contains eleven morphological descriptors, together with the corresponding tree identifier and sex label.

## Morphological Features

The dataset includes the following eleven morphological descriptors:

1. Leaf length
2. Blade width
3. Blade length
4. Petiole length
5. Petiole width
6. Leaflet length
7. Leaflet width
8. Leaflet length-to-width ratio
9. Number of leaflets
10. Internode length
11. Leaf parity

At the tree level, the mean and standard deviation of each descriptor are computed, resulting in a 22-dimensional morphological feature representation.

## Experimental Analyses

The experimental analyses are implemented in Python using Jupyter notebooks.

### Revised Experimental Notebooks

| Notebook | Description |
|---|---|
| `Baseline_Experiment_Correlation_and_Distribution_Analysis.ipynb` | Correlation and distribution analysis of morphological descriptors |
| `Baseline_Experiment_Unified_Classification_Analysis.ipynb` | Leaf-level and tree-level classification using a unified evaluation protocol |
| `Baseline_Experiment_PCA_Analysis.ipynb` | Principal Component Analysis at leaf and tree levels |
| `Baseline_Experiment_Morphological_Clustering_Analysis.ipynb` | Morphological clustering using K-Means |

The original experimental notebooks are retained for transparency. The revised notebooks should be used to reproduce the corresponding results reported in the revised manuscript.

## Requirements

The main Python libraries required to execute the revised notebooks are:

- NumPy
- pandas
- scikit-learn (version 1.6.1)
- Matplotlib
- openpyxl
- Jupyter Notebook

## Reproducibility

To reproduce the experimental analyses:

1. Download or clone this repository.
2. Install the required Python libraries.
3. Ensure that the Excel datasets and Jupyter notebooks are located in the same working directory.
4. Open and execute the corresponding revised notebooks.

## Authors

- Abdellah Bencheikh
- Chouaib Moujahdi
- Zakaria Mohammadi
- Ouafae Benkhnigue
- Jalal El Oualidi

Scientific Institute, Mohammed V University in Rabat, Morocco.

## Acknowledgements

This work was supported by the CNRST of Morocco under the PhD-Associate Scholarship-PASS program.
