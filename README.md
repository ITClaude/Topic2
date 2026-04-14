# Impact of Climate Variability on Crop Selection and Rotation Practices
## Evidence from Bugesera District, Rwanda

## Overview
This repository contains the data, Python scripts, figures, and summary outputs for the study **“Impact of Climate Variability on Crop Selection and Rotation Practices in Semi-Arid Zones.”** The analysis uses survey data from smallholder farmers in Bugesera District, Rwanda, to examine how climate variability influences crop choice, crop rotation decisions, and related adaptation practices.

## Study Objectives
This project is designed to:
- assess how climate variability affects crop selection and crop rotation practices;
- identify socioeconomic and environmental factors linked to farmer decision-making;
- generate descriptive, statistical, and modelling outputs from the survey data; and
- provide a transparent and reproducible workflow for climate-smart agriculture research.

## Dataset
The dataset is a cross-sectional farmer survey collected in Bugesera District, Rwanda. It includes variables related to:
- household and demographic characteristics;
- farm size and input use;
- perceived and geospatial climate risk;
- yield and loss outcomes; and
- adaptation responses such as crop rotation and advisory access.

**Sample used for analysis:** 240 valid farmer records  
**Primary data file:** `data/FINAL Data collected in Bugesera District-Template (1).csv`

## Repository Structure
```text
Results/
├── README.md
├── requirements.txt
├── results_summary.md
├── .gitignore
├── data/
│   ├── FINAL Data collected in Bugesera District-Template (1).csv
│   └── Topic 2-Research paper.docx
├── results/
│   ├── figures/
│   │   └── Figures/
│   └── tables/
└── src/
    ├── 01_data_quality_and_cleaning.py
    ├── 02_descriptive_analysis.py
    └── 03_models.py
```

## Analysis Workflow
### 1. Data cleaning and preparation
`src/01_data_quality_and_cleaning.py`:
- removes blank or invalid rows;
- standardises text-based entries;
- parses numeric values from mixed-format fields;
- converts landholding and yield fields into usable numeric formats; and
- saves a cleaned preview plus a data quality audit to `results/tables/`.

### 2. Descriptive and inferential analysis
`src/02_descriptive_analysis.py`:
- reports row counts and sector distribution;
- builds crosstabs for selected categorical relationships; and
- performs chi-square and Mann–Whitney tests for key comparisons.

### 3. Predictive modelling
`src/03_models.py`:
- engineers cleaned numerical and binary variables;
- prepares categorical and numerical features using preprocessing pipelines;
- trains a Random Forest classifier for reduced crop rotation; and
- evaluates feature importance using permutation importance.

## Main Outputs
The repository already includes generated outputs under `results/`, including:
- descriptive tables;
- model metrics;
- statistical test summaries;
- research figures for reporting; and
- a short analytical summary in `results_summary.md`.

## Key Results Snapshot
From the included outputs:
- 240 valid observations were used for analysis;
- reduced crop rotation was reported by 14.6% of respondents;
- advisory access was low at 8.3%;
- severe agricultural loss was highly prevalent at 92.8%; and
- the crop rotation classifier reported a cross-validated ROC-AUC of 0.808.

## Installation
Install the required packages with either of the following:

```bash
pip install -r requirements.txt
```

or

```bash
pip install pandas numpy scipy scikit-learn Pillow
```

## How to Run
From the project root, run the scripts in this order:

```bash
python src/01_data_quality_and_cleaning.py
python src/02_descriptive_analysis.py
python src/03_models.py
```

## Expected Generated Files
Running the scripts will create or refresh files in `results/tables/`, such as:
- cleaned dataset previews;
- data quality audit files;
- descriptive summaries; and
- model evaluation outputs.

## Notes
- The analysis is based on cross-sectional survey data.
- Some variables require parsing because numeric values are stored in mixed text formats.
- File paths in the scripts are relative, so the project should be run from the repository root.
- The `results/` folder contains pre-generated outputs for convenience and reporting.

## Acknowledgement
This work recognises the contribution of participating farmers in Bugesera District and the academic and research context supporting the study.
