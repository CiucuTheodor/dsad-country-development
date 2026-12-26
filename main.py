import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def replaceNAN(X):
    X = X.copy()
    means = np.nanmean(a=X, axis=0)
    pos = np.where(np.isnan(X))
    X[pos] = means[pos[1]]
    return X


def standardise(X):
    mean = np.mean(X, axis=0)
    std = np.std(X, axis=0)
    Xstd = (X - mean) / std
    return Xstd


def text_to_number(column):
    column = column.astype(str)
    for symbol in ['$', ',', '%', ' ']:
        column = column.str.replace(symbol, '', regex=False)
    return pd.to_numeric(column, errors='coerce')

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

def boxplots(Xstd_df, file_path):
    plt.figure(figsize=(12, 7))
    plt.boxplot(Xstd_df.values)
    plt.xticks(range(1, Xstd_df.shape[1] + 1), Xstd_df.columns, rotation=45, ha='right')
    plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)
    plt.title('Standardised variables and their outliers')
    plt.ylabel('Standard deviations from the mean')
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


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
            plt.text(
                j,
                i,
                round(value, 2),
                ha='center',
                va='center',
                color=color,
                fontsize=9
            )
    plt.title(title)
    plt.tight_layout()
    plt.savefig(file_path, dpi=150)


os.makedirs('./dataOUT', exist_ok=True)

raw = pd.read_csv('./dataIN/world-data-2023.csv', index_col=0)

# This country name is damaged in the source file, so we find it by its code
raw = raw.rename(
    index={raw.index[raw['Abbreviation'] == 'ST'][0]: 'Sao Tome and Principe'}
)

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

for col in table.columns:
    table[col] = text_to_number(table[col])

table['GDP_pc'] = table['GDP'] / table['Population']
table['CO2_pc'] = table['CO2'] * 1000 / table[
    'Population'
]
table['UrbanPct'] = table['UrbanPop'] / table['Population'] * 100  # % of the population
table = table.drop(columns=['GDP', 'CO2', 'UrbanPop', 'Population'])

missing = table.isna().sum(axis=1)
print('Countries in the source file:', len(table))
print('Dropped countries:', list(table.index[missing >= 3]))
table = table[missing < 3]
print('Countries kept:', len(table))
print('Missing values to replace:', table.isna().sum().sum())

table.to_csv('./dataOUT/OriginalUnits.csv')

skewness = table.skew()
print('\nSkewness:')
print(skewness.round(2))
skewed = [col for col in table.columns if skewness[col] > 2]
before = table[skewed]
for col in skewed:
    table[col] = np.log(table[col])
    table = table.rename(columns={col: 'log_' + col})
after = table[['log_' + col for col in skewed]]

X = replaceNAN(table.values)
X_df = pd.DataFrame(data=X, index=table.index, columns=table.columns)
X_df.to_csv('./dataOUT/CleanData.csv')

print('\nVariables used in the analysis:', list(X_df.columns))

Xstd = standardise(X)
Xstd_df = pd.DataFrame(data=Xstd, index=table.index, columns=table.columns)
Xstd_df.to_csv('./dataOUT/Xstd.csv')

print('\nMeans after standardisation:', Xstd.mean(axis=0).round(2))
print('Standard deviations after standardisation:', Xstd.std(axis=0).round(2))

corr = np.corrcoef(X, rowvar=False)
corr_df = pd.DataFrame(data=corr, index=table.columns, columns=table.columns)
corr_df.to_csv('./dataOUT/CorrelationMatrix.csv')

log_histograms(before, after, './dataOUT/LogHistograms.png')
boxplots(Xstd_df, './dataOUT/Boxplots.png')
correlogram(corr_df, 'Correlation matrix of the variables', './dataOUT/CorrelationMatrix.png')
plt.show()