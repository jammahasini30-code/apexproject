Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import pandas as pd
df=pd.read_csv("C:/Users/chand/Downloads/archive (6)/fifa_ranking_2022-10-06.csv")
df.head()
        team team_code association  ...  previous_rank   points  previous_points
0     Brazil       BRA    CONMEBOL  ...              1  1841.30          1837.56
1    Belgium       BEL        UEFA  ...              2  1816.71          1821.92
2  Argentina       ARG    CONMEBOL  ...              3  1773.88          1770.65
3     France       FRA        UEFA  ...              4  1759.78          1764.85
4    England       ENG        UEFA  ...              5  1728.47          1737.46

[5 rows x 7 columns]
df.shape
(211, 7)
df.columns
Index(['team', 'team_code', 'association', 'rank', 'previous_rank', 'points',
       'previous_points'],
      dtype='str')
df.info()
<class 'pandas.DataFrame'>
RangeIndex: 211 entries, 0 to 210
Data columns (total 7 columns):
 #   Column           Non-Null Count  Dtype  
---  ------           --------------  -----  
 0   team             211 non-null    str    
 1   team_code        211 non-null    str    
 2   association      211 non-null    str    
 3   rank             211 non-null    int64  
 4   previous_rank    211 non-null    int64  
 5   points           211 non-null    float64
 6   previous_points  211 non-null    float64
dtypes: float64(2), int64(2), str(3)
memory usage: 11.7 KB
>>> df.isnull().sum()
team               0
team_code          0
association        0
rank               0
previous_rank      0
points             0
previous_points    0
dtype: int64
>>> df=df.dropna()
>>> df.duplicated().sum()
np.int64(0)
>>> df=df.drop_duplicates()
>>> import matplotlib.pyplot as plt
df
>>> .boxplot(column="team")
SyntaxError: invalid syntax
>>> df.boxplot(column="team")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    df.boxplot(column="team")
  File "C:\Users\chand\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\plotting\_core.py", line 653, in boxplot_frame
    return plot_backend.boxplot_frame(
  File "C:\Users\chand\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\plotting\_matplotlib\boxplot.py", line 490, in boxplot_frame
    ax = boxplot(
  File "C:\Users\chand\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\plotting\_matplotlib\boxplot.py", line 467, in boxplot
    data = data[columns]
  File "C:\Users\chand\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\frame.py", line 4384, in __getitem__
    indexer = self.columns._get_indexer_strict(key, "columns")[1]
  File "C:\Users\chand\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 6302, in _get_indexer_strict
    self._raise_if_missing(keyarr, indexer, axis_name)
  File "C:\Users\chand\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 6352, in _raise_if_missing
    raise KeyError(f"None of [{key}] are in the [{axis_name}]")
KeyError: "None of [Index(['team'], dtype='str')] are in the [columns]"
>>> plt.show()
>>> df.boxplot(column="rank")
<Axes: >
>>> plt.show()
