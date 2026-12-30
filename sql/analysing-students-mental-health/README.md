# Analysing Students' Mental Health

A DataCamp SQL project exploring mental-health indicators among international students using PostgreSQL.

## Analysis
The query filters the dataset to international students, groups records by length of stay, and calculates the number of students and average depression (PHQ-9), social connectedness (SCS) and acculturative stress (ASISS) scores. Averages are rounded to two decimal places and results are ordered by stay in descending order.

## SQL
See [analysis.sql](analysis.sql). The query expects a table named `students` with columns `inter_dom`, `stay`, `todep`, `tosc` and `toas`. International students are identified by `inter_dom = 'Inter'`.

## Dataset
The dataset is supplied in the original DataCamp exercise and is not included here.

## Concepts practised
- Filtering with `WHERE`
- Grouping with `GROUP BY`
- Aggregation with `COUNT` and `AVG`
- Rounding with `ROUND`
- Sorting with `ORDER BY`

**Technologies:** SQL, PostgreSQL

**Author:** [Abdallah Namoura](https://github.com/a-namoura)
