# MA719-Individual-Project

## Which species of penguin is the most uniform?

In this project. I use Python and pandas to compare bill length, flipper length and body mass across 132 Adelie, Chinstrap and Gentoo penguins. I compared males and females separately within each species.

I calculated the coefficient of variation (CV) for each measurement and gave all three equal weight when averaging them. With a lower average CV meaning the penguins in that group were more alike across all measurements, and a higher avereage CV meaning they were less alike across all measurements.

## Main finding

In this sample, **Gentoos were the most uniform among males** (5.26% average CV) and **Adelies were the most uniform among females** (6.61%). Male Adelies showed the most variation of all six groups (8.04%).

## Files

| File | Contents |
| --- | --- |
| `penguins_analysis.ipynb` | Jupyter notebook with the data checks, cleaning, analysis, bar chart and test results |
| `penguins.csv` | Original dataset of 140 penguins obtained from Moodle |
| `penguin_functions.py` | Functions for summarising the sample, calculating CVs and comparing individual penguins with their group |
| `test_functions.py` | Four pytest tests for the CV and average CV calculations |
| `README.md` | Project overview, research question, main finding and file guide |
