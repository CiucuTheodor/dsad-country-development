import os

<<<<<<< HEAD
import factor_analyzer as fa
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# ---------- Functions ----------

# Replace each missing value with the mean of its column
=======
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

>>>>>>> origin/master
def replaceNAN(X):
    X = X.copy()
    means = np.nanmean(a=X, axis=0)
    pos = np.where(np.isnan(X))
    X[pos] = means[pos[1]]
    return X


<<<<<<< HEAD
# Standardise: every column gets mean 0 and standard deviation 1
=======
>>>>>>> origin/master
def standardise(X):
    mean = np.mean(X, axis=0)
    std = np.std(X, axis=0)
    Xstd = (X - mean) / std
    return Xstd


<<<<<<< HEAD
# Turn text such as "$1,234 " or "58.10%" into a number
=======
>>>>>>> origin/master
def text_to_number(column):
    column = column.astype(str)
    for symbol in ['$', ',', '%', ' ']:
        column = column.str.replace(symbol, '', regex=False)
    return pd.to_numeric(column, errors='coerce')

<<<<<<< HEAD

# Histograms of the skewed variables, before the logarithm (top) and after it (bottom)
=======
>>>>>>> origin/master
def log_histograms(before, after, file_path):
    n = before.shape[1]
    fig, axes = plt.subplots(2, n, figsize=(5 * n, 8))
    for i in range(n):
        axes[0, i].hist(before.iloc[:, i].dropna(), bins=20, color='steelblue', edgecolor='white')
        axes[0, i].set_title(before.columns[i])
        axes[1, i].hist(after.iloc[:, i].dropna(), bins=20, color='seagreen', edgecolor='white')
        axes[1, i].set_title(after.columns[i])
    axes[0, 0].set_ylabel('Number of countries')
    axes[1, 0].set_ylabel('Number of countries')
    fig.suptitle('Skewed variables before (top) and after (bottom) the logarithm')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)

<<<<<<< HEAD

# Boxplots of the standardised variables, the points outside the whiskers are outliers
=======
>>>>>>> origin/master
def boxplots(Xstd_df, file_path):
    plt.figure(figsize=(12, 7))
    plt.boxplot(Xstd_df.values)
    plt.xticks(range(1, Xstd_df.shape[1] + 1), Xstd_df.columns, rotation=45, ha='right')
    plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)
    plt.title('Standardised variables and their outliers')
    plt.ylabel('Standard deviations from the mean')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


<<<<<<< HEAD
# Correlogram: blue = negative correlation, red = positive correlation
=======
>>>>>>> origin/master
def correlogram(matrix_df, title, file_path):
    plt.figure(figsize=(11, 9))
    plt.imshow(matrix_df.values, cmap='RdBu_r', vmin=-1, vmax=1, aspect='auto')
    plt.colorbar()
    plt.xticks(range(matrix_df.shape[1]), matrix_df.columns, rotation=45, ha='right')
    plt.yticks(range(matrix_df.shape[0]), matrix_df.index)
    for i in range(matrix_df.shape[0]):
        for j in range(matrix_df.shape[1]):
            value = matrix_df.iloc[i, j]
            color = 'white' if abs(value) > 0.6 else 'black'
<<<<<<< HEAD
            plt.text(j, i, round(value, 2), ha='center', va='center', color=color, fontsize=9)
=======
            plt.text(
                j,
                i,
                round(value, 2),
                ha='center',
                va='center',
                color=color,
                fontsize=9
            )
>>>>>>> origin/master
    plt.title(title)
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


<<<<<<< HEAD
# Scree plot: eigenvalues in descending order, with the Kaiser limit at 1
def scree_plot(eigenValues, components, file_path):
    plt.figure(figsize=(9, 5))
    plt.plot(components, eigenValues, color='steelblue', marker='o')
    for i in range(len(eigenValues)):
        plt.annotate(round(eigenValues[i], 2), (i, eigenValues[i]), xytext=(4, 7), textcoords='offset points')
    plt.axhline(1, color='gray', linestyle='--', linewidth=1, label='Kaiser limit = 1')
    plt.legend()
    plt.title('Scree plot')
    plt.xlabel('Principal component')
    plt.ylabel('Eigenvalue')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


# Correlation circle: the loadings of each variable on C1 and C2
def correlation_circle(loadings_df, percent, file_path):
    plt.figure(figsize=(9, 9))
    angle = np.linspace(0, 2 * np.pi, 200)
    plt.plot(np.cos(angle), np.sin(angle), color='gray', linewidth=1)
    plt.axhline(0, color='gray', linewidth=0.5)
    plt.axvline(0, color='gray', linewidth=0.5)
    last_y = {'left': -2, 'right': -2}  # height of the last label on each side
    for variable in loadings_df.sort_values(by='C2').index:
        x = loadings_df.loc[variable, 'C1']
        y = loadings_df.loc[variable, 'C2']
        plt.annotate('', xy=(x, y), xytext=(0, 0), arrowprops={'arrowstyle': '->', 'color': 'steelblue'})
        side = 'left' if x > 0 else 'right'
        last_y[side] = max(y * 1.04, last_y[side] + 0.06)  # keep the labels from overlapping
        plt.text(x * 1.04, last_y[side], variable, fontsize=9, ha=side, va='center')
    plt.xlim(-1.4, 1.4)
    plt.ylim(-1.4, 1.4)
    plt.title('Correlation circle')
    plt.xlabel(f'C1 ({percent[0]:.1f}% of the variance)')
    plt.ylabel(f'C2 ({percent[1]:.1f}% of the variance)')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


# Countries on C1 and C2. Only the countries far from the centre are named
def countries_plot(comps_df, percent, file_path, no_of_labels=30):
    plt.figure(figsize=(12, 8))
    x = comps_df['C1'].values
    y = comps_df['C2'].values
    plt.scatter(x, y, s=35, color='steelblue', edgecolor='white')
    distance = x ** 2 + y ** 2
    named = []
    for i in reversed(np.argsort(distance)[-no_of_labels:]):
        # skip a name that would be written over another one
        if any(abs(x[i] - x[p]) < 1 and abs(y[i] - y[p]) < 0.15 for p in named):
            continue
        named.append(i)
        plt.annotate(comps_df.index[i], (x[i], y[i]), xytext=(4, 4), textcoords='offset points', fontsize=8)
    plt.axhline(0, color='gray', linewidth=0.5)
    plt.axvline(0, color='gray', linewidth=0.5)
    plt.title('Countries on the first two components')
    plt.xlabel(f'C1 ({percent[0]:.1f}% of the variance)')
    plt.ylabel(f'C2 ({percent[1]:.1f}% of the variance)')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


# ---------- DAY 1: read the raw file, clean it, standardise it ----------

=======
>>>>>>> origin/master
os.makedirs('./dataOUT', exist_ok=True)

raw = pd.read_csv('./dataIN/world-data-2023.csv', index_col=0)

# This country name is damaged in the source file, so we find it by its code
<<<<<<< HEAD
raw = raw.rename(index={raw.index[raw['Abbreviation'] == 'ST'][0]: 'Sao Tome and Principe'})
=======
raw = raw.rename(
    index={raw.index[raw['Abbreviation'] == 'ST'][0]: 'Sao Tome and Principe'}
)
>>>>>>> origin/master

# Name in the source file -> short name
useful = {
    'Birth Rate': 'BirthRate',
    'Infant mortality': 'InfantMort',
    'Maternal mortality ratio': 'MaternalMort',
    'Life expectancy': 'LifeExp',
    'Physicians per thousand': 'Physicians',
    'Out of pocket health expenditure': 'OutOfPocket',
    'Gross tertiary education enrollment (%)': 'TertiaryEdu',
    'Population: Labor force participation (%)': 'LaborForce',
    'GDP': 'GDP',
    'Co2-Emissions': 'CO2',
    'Urban_population': 'UrbanPop',
    'Population': 'Population'
}
table = raw[list(useful.keys())].rename(columns=useful)

<<<<<<< HEAD
# Text to numbers
for col in table.columns:
    table[col] = text_to_number(table[col])

# Totals depend on the size of the country, so we divide them by the population
table['GDP_pc'] = table['GDP'] / table['Population']  # dollars per person
table['CO2_pc'] = table['CO2'] * 1000 / table['Population']  # tonnes per person (CO2 is in thousands of tonnes)
table['UrbanPct'] = table['UrbanPop'] / table['Population'] * 100  # % of the population
table = table.drop(columns=['GDP', 'CO2', 'UrbanPop', 'Population'])

# Drop the countries with 3 or more missing values out of 11
=======
for col in table.columns:
    table[col] = text_to_number(table[col])

table['GDP_pc'] = table['GDP'] / table['Population']
table['CO2_pc'] = table['CO2'] * 1000 / table[
    'Population'
]
table['UrbanPct'] = table['UrbanPop'] / table['Population'] * 100  # % of the population
table = table.drop(columns=['GDP', 'CO2', 'UrbanPop', 'Population'])

>>>>>>> origin/master
missing = table.isna().sum(axis=1)
print('Countries in the source file:', len(table))
print('Dropped countries:', list(table.index[missing >= 3]))
table = table[missing < 3]
print('Countries kept:', len(table))
print('Missing values to replace:', table.isna().sum().sum())

<<<<<<< HEAD
# Keep a copy in the original units, to describe the clusters later
table.to_csv('./dataOUT/OriginalUnits.csv')

# Take the logarithm of the variables with a long right tail (skewness above 2)
=======
table.to_csv('./dataOUT/OriginalUnits.csv')

>>>>>>> origin/master
skewness = table.skew()
print('\nSkewness:')
print(skewness.round(2))
skewed = [col for col in table.columns if skewness[col] > 2]
before = table[skewed]
for col in skewed:
    table[col] = np.log(table[col])
    table = table.rename(columns={col: 'log_' + col})
after = table[['log_' + col for col in skewed]]

<<<<<<< HEAD
# Replace the remaining missing values with the column mean
=======
>>>>>>> origin/master
X = replaceNAN(table.values)
X_df = pd.DataFrame(data=X, index=table.index, columns=table.columns)
X_df.to_csv('./dataOUT/CleanData.csv')

print('\nVariables used in the analysis:', list(X_df.columns))

<<<<<<< HEAD
# Standardise, so that variables with different units can be compared
=======
>>>>>>> origin/master
Xstd = standardise(X)
Xstd_df = pd.DataFrame(data=Xstd, index=table.index, columns=table.columns)
Xstd_df.to_csv('./dataOUT/Xstd.csv')

<<<<<<< HEAD
# Check: every mean should be 0 and every standard deviation 1
print('\nMeans after standardisation:', Xstd.mean(axis=0).round(2))
print('Standard deviations after standardisation:', Xstd.std(axis=0).round(2))

# Correlation matrix
=======
print('\nMeans after standardisation:', Xstd.mean(axis=0).round(2))
print('Standard deviations after standardisation:', Xstd.std(axis=0).round(2))

>>>>>>> origin/master
corr = np.corrcoef(X, rowvar=False)
corr_df = pd.DataFrame(data=corr, index=table.columns, columns=table.columns)
corr_df.to_csv('./dataOUT/CorrelationMatrix.csv')

<<<<<<< HEAD
# ---------- DAY 1: graphs ----------

log_histograms(before, after, './dataOUT/LogHistograms.png')
boxplots(Xstd_df, './dataOUT/Boxplots.png')
correlogram(corr_df, 'Correlation matrix of the variables', './dataOUT/CorrelationMatrix.png')

# ---------- DAY 2: Principal Component Analysis ----------

observations = X_df.index.values
variables = X_df.columns.values

# Tests: is the data suitable for PCA?

# Bartlett sphericity. H0: the variables are not correlated.
# We reject H0 when the p-value is below 0.05
chi2, p_value = fa.calculate_bartlett_sphericity(Xstd_df)
print('Bartlett sphericity: chi2 =', round(chi2, 2), ' p-value =', p_value)
if p_value < 0.05:
    print('The variables are correlated, so PCA makes sense.')
else:
    print('The variables are not correlated, so PCA does not make sense!')

# KMO: above 0.5 is acceptable, above 0.8 is very good
KMO = fa.calculate_kmo(Xstd_df)
print('Overall KMO =', round(KMO[1], 3))
if KMO[1] > 0.5:
    print('The variables have enough in common for PCA.')
else:
    print('The variables do not have enough in common for PCA!')
KMO_df = pd.DataFrame(data=KMO[0], index=variables, columns=['KMO indices'])
KMO_df.to_csv('./dataOUT/KMO.csv')
print(KMO_df.round(3))

# Variance-covariance matrix of Xstd. ddof=0 divides by n, the same as np.std
# in standardise(), so cov is exactly the correlation matrix
cov = np.cov(Xstd, rowvar=False, ddof=0)

# Eigenvalues and eigenvectors, in descending order
eigenValues, eigenVectors = np.linalg.eigh(cov)
k_des = [k for k in reversed(np.argsort(eigenValues))]
X_eigenValues = eigenValues[k_des]
X_eigenVectors = eigenVectors[:, k_des]

# The sign of an eigenvector is arbitrary: make the largest value positive
for col in range(X_eigenVectors.shape[1]):
    minim = np.min(X_eigenVectors[:, col])
    maxim = np.max(X_eigenVectors[:, col])
    if np.abs(minim) > np.abs(maxim):
        X_eigenVectors[:, col] *= -1

components = ['C' + str(j + 1) for j in range(X.shape[1])]

# Variance explained by each component
percent = X_eigenValues * 100 / np.sum(X_eigenValues)
variance_df = pd.DataFrame(data={'Eigenvalue': X_eigenValues,
                                 'Variance (%)': percent,
                                 'Cumulative (%)': np.cumsum(percent)}, index=components)
variance_df.to_csv('./dataOUT/Variance.csv')
print('\n', variance_df.round(3))

# Kaiser criterion: keep the components with an eigenvalue above 1
no_components = np.sum(X_eigenValues > 1)
print('Components kept (Kaiser):', no_components)

# Principal components
principalComps = Xstd @ X_eigenVectors
principalComps_df = pd.DataFrame(data=principalComps, index=observations, columns=components)
principalComps_df.to_csv('./dataOUT/PrincipalComponents.csv')

# Factor loadings: correlations between the variables and the components
factorLoadings = X_eigenVectors * np.sqrt(X_eigenValues)
factorLoadings_df = pd.DataFrame(data=factorLoadings, index=variables, columns=components)
factorLoadings_df.to_csv('./dataOUT/FactorLoadings.csv')
print('\nFactor loadings:')
print(factorLoadings_df.iloc[:, :no_components].round(3))

# Scores: standardised principal components
scores = principalComps / np.sqrt(X_eigenValues)
scores_df = pd.DataFrame(data=scores, index=observations, columns=components)
scores_df.to_csv('./dataOUT/Scores.csv')

# Quality of the observations: how well each component represents a country
C2 = principalComps * principalComps
C2sum = np.sum(C2, axis=1)
qualityObs = np.transpose(np.transpose(C2) / C2sum)
qualityObs_df = pd.DataFrame(data=qualityObs, index=observations, columns=components)
qualityObs_df.to_csv('./dataOUT/QualityObservations.csv')

# Contribution of each observation to the variance of the components
contribObs = C2 / (X_eigenValues * X.shape[0])
contribObs_df = pd.DataFrame(data=contribObs, index=observations, columns=components)
contribObs_df.to_csv('./dataOUT/ContributionObservations.csv')

# Communalities: share of each variable explained by the first components
Rxc2 = factorLoadings * factorLoadings
commun = np.cumsum(Rxc2, axis=1)
commun_df = pd.DataFrame(data=commun, index=variables, columns=components)
commun_df.to_csv('./dataOUT/Communalities.csv')
print('\nCommunalities with', no_components, 'components:')
print(commun_df.iloc[:, no_components - 1].round(3))

# ---------- DAY 2: graphs ----------

scree_plot(X_eigenValues, components, './dataOUT/ScreePlot.png')
correlogram(factorLoadings_df.iloc[:, :no_components], 'Factor loadings', './dataOUT/FactorLoadings.png')
correlation_circle(factorLoadings_df, percent, './dataOUT/CorrelationCircle.png')
countries_plot(principalComps_df, percent, './dataOUT/Countries.png')

# Keep this as the last line: it opens all the graphs
plt.show()
=======
log_histograms(before, after, './dataOUT/LogHistograms.png')
boxplots(Xstd_df, './dataOUT/Boxplots.png')
correlogram(corr_df, 'Correlation matrix of the variables', './dataOUT/CorrelationMatrix.png')
plt.show()
>>>>>>> origin/master
