# Advanced Python for Data Science

My lab work for the course, built up lab by lab.

## Labs

| Lab | Topic | Key tools | Folder |
|-----|-------|-----------|--------|
| 1 | Python basics | data types, loops, functions, modules | `LabFolder/LabOne` |
| 2 | Numerical computing | `numpy`: arrays, broadcasting, linear algebra | `LabFolder/LabTwo` |
| 3 | Data wrangling | `pandas`: DataFrame, groupby, merge, pivot | `LabFolder/LabThree` |
| 4 | Visualisation | `matplotlib`, `seaborn` | `LabFolder/LabFour` |
| 5 | Machine learning | `scikit-learn`: pipelines, metrics, CV | `LabFolder/LabFive` |
| 6 | Generators & streaming | `yield`, generator expressions, pipelines | `LabFolder/LabSix` |

## Run it

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python LabFolder/LabTwo/numpy_basics.py
```

## Learning path

Python basics -> NumPy (fast math) -> Pandas (tables) -> Plots (insight) -> Sklearn (prediction)
