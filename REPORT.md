# Lab 9 - Machine Learning Introduction Report

## 1. Dataset

The selected dataset is Red Wine Quality. It contains physicochemical measurements
for 1599 red-wine samples. The source is the Kaggle Red Wine Quality dataset,
which is derived from the UCI Wine Quality dataset.

This dataset differs from the instructor's House Data demonstration.

## 2. Data Loading

The CSV uses semicolon separators, so the script uses:

```python
pd.read_csv("winequality-red.csv", sep=";", quotechar='"')
```

The DataFrame is inspected with `head()`, `tail()`, `shape`, and `columns`.

## 3. Prediction Design

| Role | Column |
|---|---|
| Target | `quality` |
| Features | fixed acidity, volatile acidity, citric acid, residual sugar, chlorides, free sulfur dioxide, total sulfur dioxide, density, pH, sulphates, alcohol |

Each row represents one red-wine sample. The target is the numeric quality score
for that sample. The feature columns are the numeric measurements that could be
used as inputs in a later regression problem.

No machine learning model is trained in this lab.

## 4. Edge Case and Verification

The semicolon delimiter is a loading edge case. The script also verifies whether
the dataframe has missing values and reports duplicate rows.

The expected evidence is:

- first five rows
- last five rows
- shape: `(1599, 12)`
- 12 column names
- target and candidate feature list

## 5. Viva Explanation

A supervised prediction problem uses input features to predict a labeled target.
In this dataset, each row is a labeled wine sample and `quality` is the label.
The remaining columns are candidate inputs. This lab stops before model training
because the objective is data gathering and loading.
