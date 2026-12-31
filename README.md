# Analysis of Country Development

**Team:** Ciucu Theodor, Stanciu Stefan

## 1. Introduction

Our goal is to examine how developed the countries of the world are, by looking at their health, education and economy. We wanted to find out which of these indicators are related to each other and which countries are similar.

The data was obtained from Kaggle, from the *Global Country Information Dataset 2023*. After removing 10 countries with 3 or more missing values, our model has 11 variables and **185 observations**. We used the country names as the labels of the observations.

| Label | Description |
|---|---|
| BirthRate | Births per 1,000 people |
| InfantMort | Infant deaths per 1,000 births |
| MaternalMort | Deaths of mothers per 100,000 births |
| LifeExp | Life expectancy (years) |
| Physicians | Doctors per 1,000 people |
| OutOfPocket | Health costs paid directly by people (%) |
| TertiaryEdu | Enrolment in higher education (%) |
| LaborForce | People who work or look for work (%) |
| GDP_pc | GDP per person ($) |
| CO2_pc | CO2 emissions per person (tonnes) |
| UrbanPct | People who live in cities (%) |

## 2. Analysis overview

We chose two methods. Principal component analysis (PCA) allows us to see the information in a more compact way, using a few components instead of 11 variables. Hierarchical cluster analysis (HCA) helps us find groups of similar countries.

Before the analysis, we replaced the 21 missing values left with the mean of each variable and we standardised the data, because the variables have different units. For MaternalMort, GDP_pc and CO2_pc we used the logarithm, since a few countries had much higher values than the rest. These variables have "log_" in front of their name in the charts.

We also checked if our data is suitable for PCA. The KMO index is 0.886, which is very good, and the p-value of the Bartlett test is almost 0. This means that our variables are related enough to continue.

## 3. Results and charts

### Correlations

<img src="dataOUT/CorrelationMatrix.png" alt="Correlation matrix" width="560">

On the correlation matrix, most of our variables present strong relationships with one another. The strongest one is between infant mortality and life expectancy (-0.93), meaning that in countries where many infants die, people also live shorter lives.

GDP per person is strongly related to life expectancy (0.83), so people in richer countries usually live longer. On the other hand, OutOfPocket and LaborForce have weak relationships with all the other variables. This suggests that they do not tell us much about how developed a country is.

### Principal components

Moving on to the eigenvalues, only the first two components have a value above 1 (7.08 and 1.22), so we kept these two. Together they explain **75.5%** of the information in our data.

<img src="dataOUT/CorrelationCircle.png" alt="Correlation circle" width="560">

* **For the first principal component (64.4%):**

This component represents the level of development. Birth rate and mortality are on the right side, while GDP, life expectancy and education are on the left side. This means that countries with a high score are less developed. Chad has the highest score (5.73), while Germany has a score of -3.60.

* **For the second principal component (11.1%):**

This component is mainly about LaborForce (0.79) and OutOfPocket (-0.73). Countries with a high score have more people who work and lower health costs paid directly by people. It explains much less than the first one, so we did not base our conclusions on it.

The communalities show how much of each variable is explained by the two components together. MaternalMort (0.875) and GDP_pc (0.870) have the highest values, so they are represented very well. UrbanPct has the lowest one (0.529), meaning that almost half of its information is lost.

### Clusters

For the clusters, we stopped before the biggest jump in distance between two merges. This gave us 2 groups of countries, K1 and K2.

<img src="dataOUT/Clusters.png" alt="Clusters on the first two components" width="560">

| Mean | K1 (45 countries) | K2 (140 countries) |
|---|---:|---:|
| Life expectancy (years) | 62.1 | 75.4 |
| Infant deaths per 1,000 births | 49.6 | 12.7 |
| Doctors per 1,000 people | 0.19 | 2.29 |
| Higher education enrolment (%) | 7.8 | 47.4 |
| GDP per person ($) | 1,213 | 17,868 |

K1 contains the less developed countries. 39 of them are from Africa, such as Chad and Nigeria, and the other 6 are Afghanistan, Haiti, Pakistan, Yemen, East Timor and Solomon Islands. On average, people from K1 live about 13 years less than people from K2, and they have far fewer doctors.

K2 contains all the other countries. Both Germany and India are here, so being in K2 does not mean that a country is rich.

## 4. Main observations

* The two groups are separated from left to right on the chart, so the level of development is what makes them different. The second component does not separate them.
* There is no empty space between the groups. For example, Nepal is in K2 and Ghana is in K1, but they are very close to each other on the chart.
* LaborForce is higher in K1 (67.3%) than in K2 (61.2%). We found this interesting, because it shows that more people working does not always mean a more developed country.
* CO2 emissions are much higher in K2 (5.48 tonnes per person) than in K1 (0.41). This suggests that more developed countries also tend to pollute more.

## 5. Conclusion

By using PCA and HCA, we were able to see that health, education and income are strongly connected. A country with good results in one of them usually has good results in the others too. We also found a group of 45 countries that are clearly behind the rest.

However, the limit between the two groups is not very exact. We also tried the analysis with only the 170 countries that have no missing values, and the groups changed to 80 and 90 countries. For this reason, we think that the countries in the middle could belong to either group.

Overall, the analysis achieved its purpose, because we managed to describe 185 countries in a much simpler way.
