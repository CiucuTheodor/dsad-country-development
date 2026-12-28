import os

import factor_analyzer as fa
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.cluster.hierarchy as hclust


# ---------- Functions ----------

# Replace each missing value with the mean of its column
def replaceNAN(X):
    X = X.copy()
    means = np.nanmean(a=X, axis=0)
    pos = np.where(np.isnan(X))
    X[pos] = means[pos[1]]
    return X


# Standardise: every column gets mean 0 and standard deviation 1
def standardise(X):
    mean = np.mean(X, axis=0)
    std = np.std(X, axis=0)
    Xstd = (X - mean) / std
    return Xstd


# Turn text such as "$1,234 " or "58.10%" into a number
def text_to_number(column):
    column = column.astype(str)
    for symbol in ['$', ',', '%', ' ']:
        column = column.str.replace(symbol, '', regex=False)
    return pd.to_numeric(column, errors='coerce')


# Correlogram: blue = negative correlation, red = positive correlation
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
            plt.text(j, i, round(value, 2), ha='center', va='center', color=color, fontsize=9)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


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


# h = the hierarchy, one row for each junction (merge of two clusters)
# Returns the height of the cut, the junction before the biggest jump
# in distance, and the number of junctions
def threshold(h):
    m = np.shape(h)[0]
    dist_1 = h[1:m, 2]
    dist_2 = h[0:m - 1, 2]
    diff = dist_1 - dist_2
    j = np.argmax(diff)
    t = (h[j, 2] + h[j + 1, 2]) / 2
    return t, j, m


# Cut the hierarchy into k clusters
def cluster_distribution(h, k):
    n = np.shape(h)[0] + 1
    g = np.arange(0, n)  # at the start every country is its own cluster
    for i in range(n - k):  # n - k merges leave k clusters
        k1 = h[i, 0]
        k2 = h[i, 1]
        g[g == k1] = n + i
        g[g == k2] = n + i
    g_ = pd.Categorical(g)
    return ['K' + str(i + 1) for i in g_.codes]


# Dendrogram: the hierarchy drawn as a tree, cut at the height t
def dendrogram(h, labels, t, file_path):
    plt.figure(figsize=(24, 9))
    hclust.set_link_color_palette(['steelblue', 'darkorange', 'seagreen'])
    hclust.dendrogram(h, labels=labels, color_threshold=t, above_threshold_color='gray', leaf_font_size=6)
    plt.axhline(t, color='red', linestyle='--', linewidth=1, label=f'cut at {t:.2f}')
    plt.legend()
    plt.title('Dendrogram (Ward method, Euclidean distance)')
    plt.ylabel('Distance')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


# Countries on C1 and C2, one color for each cluster
def clusters_plot(comps_df, g, percent, file_path):
    plt.figure(figsize=(12, 8))
    colors = ['steelblue', 'darkorange', 'seagreen']
    g = np.array(g)
    for i, cluster in enumerate(np.unique(g)):
        chosen = comps_df[g == cluster]
        plt.scatter(chosen['C1'], chosen['C2'], s=35, color=colors[i % 3], edgecolor='white',
                    label=f'{cluster} ({len(chosen)} countries)')
    plt.legend()
    plt.axhline(0, color='gray', linewidth=0.5)
    plt.axvline(0, color='gray', linewidth=0.5)
    plt.title('Clusters on the first two components')
    plt.xlabel(f'C1 ({percent[0]:.1f}% of the variance)')
    plt.ylabel(f'C2 ({percent[1]:.1f}% of the variance)')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


# ---------- DAY 1: read the raw file, clean it, standardise it ----------

os.makedirs('./dataOUT', exist_ok=True)

raw = pd.read_csv('./dataIN/world-data-2023.csv', index_col=0)

# This country name is damaged in the source file, so we find it by its code
raw = raw.rename(index={raw.index[raw['Abbreviation'] == 'ST'][0]: 'Sao Tome and Principe'})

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

# Text to numbers
for col in table.columns:
    table[col] = text_to_number(table[col])

# Totals depend on the size of the country, so we divide them by the population
table['GDP_pc'] = table['GDP'] / table['Population']  # dollars per person
table['CO2_pc'] = table['CO2'] * 1000 / table['Population']  # tonnes per person (CO2 is in thousands of tonnes)
table['UrbanPct'] = table['UrbanPop'] / table['Population'] * 100  # % of the population
table = table.drop(columns=['GDP', 'CO2', 'UrbanPop', 'Population'])

# Drop the countries with 3 or more missing values out of 11
missing = table.isna().sum(axis=1)
print('Countries in the source file:', len(table))
print('Dropped countries:', list(table.index[missing >= 3]))
table = table[missing < 3]
print('Countries kept:', len(table))
print('Missing values to replace:', table.isna().sum().sum())

# Keep a copy in the original units, to describe the clusters later
original = table.copy()

# Take the logarithm of the variables with a long right tail (skewness above 2)
skewness = table.skew()
print('\nSkewness:')
print(skewness.round(2))
for col in table.columns:
    if skewness[col] > 2:
        table[col] = np.log(table[col])
        table = table.rename(columns={col: 'log_' + col})

# Replace the remaining missing values with the column mean
X = replaceNAN(table.values)
X_df = pd.DataFrame(data=X, index=table.index, columns=table.columns)

print('\nVariables used in the analysis:', list(X_df.columns))

# Standardise, so that variables with different units can be compared
Xstd = standardise(X)
Xstd_df = pd.DataFrame(data=Xstd, index=table.index, columns=table.columns)

# Check: every mean should be 0 and every standard deviation 1
print('\nMeans after standardisation:', Xstd.mean(axis=0).round(2))
print('Standard deviations after standardisation:', Xstd.std(axis=0).round(2))

# Correlation matrix
corr = np.corrcoef(X, rowvar=False)
corr_df = pd.DataFrame(data=corr, index=table.columns, columns=table.columns)

# ---------- DAY 1: graph ----------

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

# Factor loadings: correlations between the variables and the components
factorLoadings = X_eigenVectors * np.sqrt(X_eigenValues)
factorLoadings_df = pd.DataFrame(data=factorLoadings, index=variables, columns=components)
factorLoadings_df.to_csv('./dataOUT/FactorLoadings.csv')
print('\nFactor loadings:')
print(factorLoadings_df.iloc[:, :no_components].round(3))

# ---------- DAY 2: graphs ----------

scree_plot(X_eigenValues, components, './dataOUT/ScreePlot.png')
correlation_circle(factorLoadings_df, percent, './dataOUT/CorrelationCircle.png')

# ---------- DAY 3: Hierarchical Cluster Analysis ----------

# Hierarchy: at each junction Ward merges the two clusters that
# increase the variance inside the clusters the least
h = hclust.linkage(Xstd, method='ward', metric='euclidean')

# Maximum stability partition: cut where the distance jumps the most
t, j, m = threshold(h)
k = m - j
print('threshold =', round(t, 3), ' junction with the maximum difference =', j, ' no. of junctions =', m)
print('Number of clusters in the maximum stability partition:', k)

g = cluster_distribution(h, k)
g_df = pd.DataFrame(data=g, index=observations, columns=['Cluster'])
g_df.to_csv('./dataOUT/OptimalPartition.csv')

# Mean of each variable in each cluster, in the original units
means_df = original.groupby(np.array(g)).mean()
means_df.insert(0, 'No. of countries', pd.Series(g).value_counts())
means_df.to_csv('./dataOUT/ClusterMeans.csv')
print('\nCluster means:')
print(means_df.T.round(2))

# ---------- DAY 3: graphs ----------

dendrogram(h, observations, t, './dataOUT/Dendrogram.png')
clusters_plot(principalComps_df, g, percent, './dataOUT/Clusters.png')

# Keep this as the last line: it opens all the graphs
plt.show()
