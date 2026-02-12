# 🧹 Data Cleaning Framework

![Day 05](https://img.shields.io/badge/Day-05-purple?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)

> **Day 5 of 30-Day Challenge** | A reusable, modular Python framework to transform messy raw data into production-ready datasets.

## 🎯 The Problem

Data Scientists and Analysts spend **80% of their time** cleaning data. 
Manual cleaning is:
- **Error-prone**: Hard to replicate consistently.
- **Time-consuming**: Repetitive tasks consume hours of engineering time.
- **Unscalable**: Manual steps can't be part of an automated pipeline.

## 🛠️ The Solution: My Data Cleaning Pipeline

I built a class-based framework that makes data cleaning **transparent**, **reproducible**, and **fast**.

### Key Features:
- ✅ **Standardization**: Automatically converts all column names to `snake_case`.
- ✅ **Intelligent Filling**: Strategies for handling missing data (mean, median, mode, or custom defaults).
- ✅ **Outlier Protection**: Built-in IQR (Interquartile Range) method to detect and handle data anomalies.
- ✅ **Strict Typing**: Seamless conversion of object columns to proper `datetime` or `numeric` types.
- ✅ **Deduplication**: One-step logic to ensure data uniqueness.

## 🚀 How to Use

```python
from cleaner import DataCleaningPipeline

# Initialize with a pandas DataFrame
pipeline = DataCleaningPipeline(your_df)

# Fluent interface for cleaning
cleaned_df = (pipeline
    .standardize_column_names()
    .drop_duplicates()
    .handle_missing_values({'age': 'median'})
    .remove_outliers_iqr('income')
    .get_data())
```

## 📈 Impact

Applying this framework to real-world datasets helps:
- Decrease pre-processing time by **~50%**.
- Ensure **100% consistent** formatting across team projects.
- Reduce "Garbage In, Garbage Out" issues in downstream ML models.

---

⭐ **Part of my 30-Day Project Challenge** - Solving real-world data problems every day!

#DataCleaning #Python #Pandas #DataEngineering #30DayChallenge #DataScience
