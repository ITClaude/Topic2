# Impact of Climate Variability on Crop Selection and Rotation Practices
## Evidence from Bugesera District, Rwanda

## Project Overview
This repository contains the dataset, Python scripts, generated figures, tables, and summary outputs for the study **“Impact of Climate Variability on Crop Selection and Rotation Practices in Semi-Arid Zones.”** The analysis is based on survey data collected from smallholder farmers in Bugesera District, Rwanda, and examines how climate variability shapes crop selection, crop rotation, and related adaptation practices.

## Study Objectives
The project aims to:
- assess the effect of climate variability on crop selection and crop rotation practices;
- identify socioeconomic and environmental factors associated with farmer decision-making;
- generate descriptive, inferential, and predictive outputs from the survey data; and
- provide a clear and reproducible workflow for climate-smart agriculture research.

## Dataset
The repository uses a cross-sectional farmer survey from Bugesera District, Rwanda. The dataset includes variables on:
- household and demographic characteristics;
- farm size and agricultural inputs;
- perceived and geospatial climate risk;
- yield and loss outcomes; and
- adaptation responses such as crop rotation and advisory access.

**Sample used for analysis:** 240 valid farmer records  
**Primary data file:** `data/FINAL Data collected in Bugesera District-Template (1).csv`

## Repository Structure
```text
Final/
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
`src/01_data_quality_and_cleaning.py`
- removes blank or invalid records;
- standardises text-based responses;
- parses numeric values from mixed-format fields;
- converts landholding and yield variables into usable numeric formats; and
- saves cleaned previews and a data quality audit in `results/tables/`.

### 2. Descriptive and inferential analysis
`src/02_descriptive_analysis.py`
- reports row counts and sector distributions;
- creates crosstabs for selected categorical relationships; and
- performs chi-square and Mann–Whitney tests for key comparisons.

### 3. Predictive modelling
`src/03_models.py`
- engineers cleaned numerical and binary variables;
- prepares categorical and numerical predictors through preprocessing pipelines;
- trains a Random Forest classifier for reduced crop rotation; and
- evaluates model performance and feature importance.

## Main Outputs
Pre-generated outputs are included in `results/` for easy review. These include:
- descriptive tables;
- statistical test summaries;
- model performance metrics;
- publication-style figures; and
- a concise interpretation in `results_summary.md`.

## Key Results Snapshot
Based on the included outputs:
- **240** valid observations were analysed;
- **14.6%** of respondents reported reduced crop rotation;
- **8.3%** reported access to advisory services;
- **92.8%** reported severe agricultural loss; and
- the crop rotation classifier achieved a cross-validated **ROC-AUC of 0.808**.

## Installation
Install the required packages with:

```bash
pip install -r requirements.txt
```

Alternatively, install the core dependencies manually:

```bash
pip install pandas numpy scipy scikit-learn Pillow
```

## How to Run
From the project root, run the scripts in the following order:

```bash
python src/01_data_quality_and_cleaning.py
python src/02_descriptive_analysis.py
python src/03_models.py
```

## Expected Outputs
Running the scripts will generate or refresh files in `results/tables/` and `results/figures/`, including:
- cleaned data previews;
- data quality audit files;
- descriptive statistics;
- crosstab outputs and statistical test summaries; and
- model evaluation and feature importance outputs.

## Notes
- The analysis is based on cross-sectional survey data.
- Some fields require parsing because numeric values are stored in mixed text formats.
- File paths in the scripts are relative, so commands should be run from the repository root.
- The `results/` directory already contains generated outputs for convenience.

## Acknowledgement
This work recognises the contribution of participating farmers in Bugesera District and the wider academic and research context supporting the study.
