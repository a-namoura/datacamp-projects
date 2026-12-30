# Analysing Crime in Los Angeles

A DataCamp project exploring when and where crimes are recorded in Los Angeles, along with victim age groups.

## Questions explored
- At what hour are the most crimes recorded?
- Which LAPD area has the most recorded crimes during the night (22:00–03:59)?
- How are recorded crimes distributed across victim age groups?

Uses pandas for filtering and grouping, NumPy for the open-ended age interval, and Matplotlib/Seaborn for visualisation.

## Run
Install dependencies with `python -m pip install pandas numpy matplotlib seaborn`. Download `crimes.csv` from the original DataCamp exercise and place it beside `los_angeles_crimes.py`, then run:

```bash
python los_angeles_crimes.py
```

The dataset is not included. Age zero may represent an unknown age, not an infant.

**Source:** [DataCamp](https://www.datacamp.com/) · Los Angeles crime data based on [Los Angeles Open Data](https://data.lacity.org/).
