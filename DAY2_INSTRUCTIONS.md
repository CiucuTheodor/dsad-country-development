# Day 2: Principal Component Analysis (PCA)

`main.py` already contains day 1 (data cleaning) and day 2 (PCA). Your job today is to run it, check the results and learn to explain the PCA part, because the grade comes from questions about the code.

## 1. Run it

1. Unzip the project and open the `DSAD_Project` folder in PyCharm.
2. Open the PyCharm terminal and run `pip install -r requirements.txt`.
3. Run `main.py`. The graphs open in PyCharm, and all tables and graphs are saved in `dataOUT`.

## 2. What day 1 gives you

The data has 185 countries and 11 variables about health, education and economy. Missing values are filled with the column mean. Three very skewed variables are in logarithms: maternal mortality, GDP per capita and CO2 per capita. `Xstd` is the standardised data (mean 0, standard deviation 1), and PCA starts from it.

## 3. What the PCA code does, in order

Find `DAY 2: Principal Component Analysis` in `main.py` and follow along.

| Step | What it does | Our result |
|---|---|---|
| Bartlett test | Checks that the variables are correlated. We need p-value < 0.05 | p-value shown as 0.0, so extremely small |
| KMO | Checks that the variables have enough in common. Above 0.5 is acceptable, above 0.8 is very good | 0.886 |
| `np.cov` | Covariance matrix of `Xstd`, the same as the correlation matrix | |
| `np.linalg.eigh` | Eigenvalues (variance of each component) and eigenvectors (weights of the variables) | |
| Sorting | Puts the components in descending order of variance | |
| Kaiser criterion | Keeps the components with an eigenvalue above 1 | 2 components, 75.5% of the variance |
| `principalComps` | The new coordinates of each country: `Xstd @ X_eigenVectors` | |
| `factorLoadings` | Correlations between the variables and the components | see section 4 |
| `scores` | The components, standardised | |
| `qualityObs` | How well each component represents a country | |
| `contribObs` | How much each country contributes to a component | |
| `commun` | How much of each variable the first components explain | lowest: UrbanPct, 0.53 |

## 4. What the results mean

- **C1 (64.4% of the variance) is the level of development.** Birth rate, infant mortality and maternal mortality have loadings above 0.9. Life expectancy and GDP per capita are below -0.9. **A high C1 means a less developed country.**
- **C2 (11.1%) contrasts labor force participation (0.79) with out-of-pocket health spending (-0.73).**

## 5. The graphs

- **ScreePlot.png:** the line drops sharply after C1, and only C1 and C2 are above 1.
- **FactorLoadings.png:** which variables are linked to each component. Strong colors mean strong links.
- **CorrelationCircle.png:** arrows close together are positively correlated, opposite arrows are negatively correlated. A long arrow means the variable is well represented.
- **Countries.png:** less developed countries are on the right (Chad, Somalia), more developed ones on the left (Greece, Australia).

## 6. Questions to practise

1. **Why standardise before PCA?** The variables have different units. Without it, the ones with the largest numbers would dominate.
2. **What is an eigenvalue here?** The variance of a component. They add up to 11, the number of variables.
3. **Why keep 2 components?** Only two have an eigenvalue above 1, meaning they explain more than one original variable. Together they explain 75.5%.
4. **Why `ddof=0` in `np.cov`?** `np.std` in `standardise` also divides by n, so the diagonal is exactly 1.
5. **Why multiply some eigenvectors by -1?** Their sign is arbitrary. We make the largest value positive so the results are easier to read.
6. **What is the difference between loadings and eigenvectors?** Eigenvectors are weights. Loadings are correlations: the eigenvector times the square root of the eigenvalue.
7. **What is a weak point?** The first two components explain UrbanPct only 53%, and C2 depends mostly on two variables.

Tip: change the Kaiser limit or remove a variable, run again and see what changes. It is the fastest way to understand the code.
