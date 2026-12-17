# Task Week 09 - Machine Learning Data Gathering and Loading

This submission completes Lab 9 using a dataset different from the House Data
demonstration. It loads the Red Wine Quality CSV with pandas and inspects it
without training a machine learning model.

## Files

- `task_week_09.py` - runnable Python script
- `Task_Week_09.ipynb` - notebook-style lab solution
- `winequality-red.csv` - downloaded dataset CSV
- `captured_output.txt` - captured terminal output
- `interpretation.txt` - target, feature, edge-case, and viva notes

## Dataset

- Kaggle source:
  https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009
- Original UCI source:
  https://archive.ics.uci.edu/dataset/186/wine+quality
- Kaggle page label: "Red Wine Quality"
- Reproducible CSV mirror:
  https://raw.githubusercontent.com/Udit-Kalra-1117/PCA-Red-Wine-Quality-CSV/main/winequality-red.csv
- Usage: public educational dataset; no restricted or private information.

## Run

```bash
cd Task_Week_09
python3 -m pip install -r requirements.txt
python3 task_week_09.py
```

Requirements: `pandas` and `python3`.

## Measurable outcomes

- The script displays `head()` and `tail()`.
- It prints `(rows, columns)` using `shape`.
- It prints all dataframe columns.
- `quality` is selected as the possible prediction target.
- The other 11 numeric columns are candidate input features.
