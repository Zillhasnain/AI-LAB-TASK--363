# Task Week 10 - Machine Learning EDA and Pre-Processing

This submission continues Lab 9 with the exact same Red Wine Quality dataset
and keeps `quality` as the prediction target.

## Files

- `task_week_10.py` - runnable EDA and preprocessing script
- `Task_Week_10.ipynb` - notebook-style lab solution
- `winequality-red-processed.csv` - cleaned copy of the Lab 9 dataset
- `quality_distribution.png` - quality and alcohol distributions
- `captured_output.txt` - terminal output and verification evidence
- `preprocessing_log.txt` - before/after counts and decisions
- `requirements.txt` - Python dependencies

## Run

```bash
cd Task_Week_10
python3 -m pip install -r requirements.txt
python3 task_week_10.py
```

## Dataset and target

- Raw source:
  https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009
- Lab 9 local raw file: `../Task_Week_09/winequality-red.csv`
- Target: `quality`
- Candidate features: the 11 remaining physicochemical measurements
- Raw shape: 1599 rows x 12 columns
- Processed shape: 1359 rows x 12 columns

The raw CSV is semicolon-separated and is left unchanged. The script reads that
file and writes a comma-separated processed copy only after duplicate removal.

## Preprocessing

1. Removed 240 exact duplicate records.
2. Made no missing-value change because the dataset has zero missing values.
3. Kept all columns numeric; no categorical encoding was required.
4. Did not remove IQR outliers because the flagged values are plausible
   physicochemical measurements rather than proven errors.
5. Kept `quality` as an integer target and separated it from the feature matrix.

## External code and data

The data is the public Red Wine Quality dataset listed in Lab 9. Pandas and
Matplotlib are used for data inspection, preprocessing, and plotting. No
external implementation or third-party notebook code was used.
