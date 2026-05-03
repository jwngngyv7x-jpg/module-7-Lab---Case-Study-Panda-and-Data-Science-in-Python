Python 3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
import pandas as pd
df = pd.read_csv('telco_churn.csv')
df.head()
  State  Account length  ...  Customer service calls  Churn
0    KS             128  ...                     1.0  False
1    OH             107  ...                     1.0  False
2    NJ             137  ...                     0.0  False
3    OH              84  ...                     2.0  False
4    OK              75  ...                     3.0  False

[5 rows x 20 columns]
df.head(10)
  State  Account length  ...  Customer service calls  Churn
0    KS             128  ...                     1.0  False
1    OH             107  ...                     1.0  False
2    NJ             137  ...                     0.0  False
3    OH              84  ...                     2.0  False
4    OK              75  ...                     3.0  False
5    AL             118  ...                     0.0  False
6    MA             121  ...                     3.0    NaN
7    MO             147  ...                     0.0  False
8    LA             117  ...                     1.0  False
9    WV             141  ...                     0.0  False

[10 rows x 20 columns]
tempdict = {'col1' :[1,2,3], 'col2' :[4,5,6], 'col3' =[7,8,9]}
SyntaxError: ':' expected after dictionary key
tempdict = {'col1' :[1,2,3], 'col2' :[4,5,6], 'col3' :[7,8,9]}
dictdf = pd.DataFrame.from_dict(tempdict)
dictdf.head()
   col1  col2  col3
0     1     4     7
1     2     5     8
2     3     6     9
df.tail()
     State  Account length  ...  Customer service calls  Churn
3328    AZ             192  ...                     2.0  False
3329    WV              68  ...                     3.0  False
3330    RI              28  ...                     2.0  False
3331    CT             184  ...                     2.0  False
3332    TN              74  ...                     0.0  False

[5 rows x 20 columns]
df.tail(15)
     State  Account length  ...  Customer service calls  Churn
3318    OK              52  ...                     2.0  False
3319    WY              89  ...                     3.0  False
3320    GA             122  ...                     4.0   True
3321    VT              60  ...                     3.0  False
3322    MD              62  ...                     4.0   True
3323    IN             117  ...                     5.0   True
3324    WV             159  ...                     1.0  False
3325    OH              78  ...                     2.0  False
3326    OH              96  ...                     1.0  False
3327    SC              79  ...                     2.0  False
3328    AZ             192  ...                     2.0  False
3329    WV              68  ...                     3.0  False
3330    RI              28  ...                     2.0  False
3331    CT             184  ...                     2.0  False
3332    TN              74  ...                     0.0  False

[15 rows x 20 columns]
df.columns
Index(['State', 'Account length', 'Area code', 'International plan',
       'Voice mail plan', 'Number vmail messages', 'Total day minutes',
       'Total day calls', 'Total day charge', 'Total eve minutes',
       'Total eve calls', 'Total eve charge', 'Total night minutes',
       'Total night calls', 'Total night charge', 'Total intl minutes',
       'Total intl calls', 'Total intl charge', 'Customer service calls',
       'Churn'],
      dtype='str')
df.dtypes
State                         str
Account length              int64
Area code                   int64
International plan            str
Voice mail plan               str
Number vmail messages       int64
Total day minutes         float64
Total day calls           float64
Total day charge          float64
Total eve minutes         float64
Total eve calls           float64
Total eve charge          float64
Total night minutes       float64
Total night calls         float64
Total night charge        float64
Total intl minutes        float64
Total intl calls            int64
Total intl charge         float64
Customer service calls    float64
Churn                      object
dtype: object
df.descripe()
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    df.descripe()
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/generic.py", line 6206, in __getattr__
    return object.__getattribute__(self, name)
AttributeError: 'DataFrame' object has no attribute 'descripe'. Did you mean: 'describe'?
df.descripe(include= 'object')
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    df.descripe(include= 'object')
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/generic.py", line 6206, in __getattr__
    return object.__getattribute__(self, name)
AttributeError: 'DataFrame' object has no attribute 'descripe'. Did you mean: 'describe'?
df.State
0       KS
1       OH
2       NJ
3       OH
4       OK
        ..
3328    AZ
3329    WV
3330    RI
3331    CT
3332    TN
Name: State, Length: 3333, dtype: str
df['Internationl plan']
Traceback (most recent call last):
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/indexes/base.py", line 3641, in get_loc
    return self._engine.get_loc(casted_key)
  File "pandas/_libs/index.pyx", line 168, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 197, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7668, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7676, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'Internationl plan'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    df['Internationl plan']
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/frame.py", line 4378, in __getitem__
    indexer = self.columns.get_loc(key)
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/indexes/base.py", line 3648, in get_loc
    raise KeyError(key) from err
KeyError: 'Internationl plan'
df['International plan']
0        No
1        No
2        No
3       Yes
4       Yes
       ... 
3328     No
3329     No
3330     No
3331    Yes
3332     No
Name: International plan, Length: 3333, dtype: str
df[['State', 'International plan']]
     State International plan
0       KS                 No
1       OH                 No
2       NJ                 No
3       OH                Yes
4       OK                Yes
...    ...                ...
3328    AZ                 No
3329    WV                 No
3330    RI                 No
3331    CT                Yes
3332    TN                 No

[3333 rows x 2 columns]
df.State.unique()
<StringArray>
['KS', 'OH', 'NJ', 'OK', 'AL', 'MA', 'MO', 'LA', 'WV', 'IN', 'RI', 'IA', 'MT',
 'NY', 'ID', 'VT', 'VA', 'TX', 'FL', 'CO', 'AZ', 'SC', 'NE', 'WY', 'HI', 'IL',
 'NH', 'GA', 'AK', 'MD', 'AR', 'WI', 'OR', 'MI', 'DE', 'UT', 'CA', 'MN', 'SD',
 'NC', 'WA', 'NM', 'NV', 'DC', 'KY', 'ME', 'MS', 'TN', 'PA', 'CT', 'ND']
Length: 51, dtype: str
df.Churn.unique()
array([False, nan, True], dtype=object)
df.head()
  State  Account length  ...  Customer service calls  Churn
0    KS             128  ...                     1.0  False
1    OH             107  ...                     1.0  False
2    NJ             137  ...                     0.0  False
3    OH              84  ...                     2.0  False
4    OK              75  ...                     3.0  False

[5 rows x 20 columns]
df(df['International plan']== 'No')
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    df(df['International plan']== 'No')
TypeError: 'DataFrame' object is not callable
df[df['International plan']== 'No']
     State  Account length  ...  Customer service calls  Churn
0       KS             128  ...                     1.0  False
1       OH             107  ...                     1.0  False
2       NJ             137  ...                     0.0  False
6       MA             121  ...                     3.0    NaN
8       LA             117  ...                     1.0  False
...    ...             ...  ...                     ...    ...
3327    SC              79  ...                     2.0  False
3328    AZ             192  ...                     2.0  False
3329    WV              68  ...                     3.0  False
3330    RI              28  ...                     2.0  False
3332    TN              74  ...                     0.0  False

[3010 rows x 20 columns]
df[(df['International plan']== 'No') (df['Churn']== False)]
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    df[(df['International plan']== 'No') (df['Churn']== False)]
TypeError: 'Series' object is not callable
df[(df['International plan']== 'No') & (df['Churn']== False)]
     State  Account length  ...  Customer service calls  Churn
0       KS             128  ...                     1.0  False
1       OH             107  ...                     1.0  False
2       NJ             137  ...                     0.0  False
8       LA             117  ...                     1.0  False
11      RI              74  ...                     0.0  False
...    ...             ...  ...                     ...    ...
3327    SC              79  ...                     2.0  False
3328    AZ             192  ...                     2.0  False
3329    WV              68  ...                     3.0  False
3330    RI              28  ...                     2.0  False
3332    TN              74  ...                     0.0  False

[2656 rows x 20 columns]
df[(df['International plan']== 'No') & (df['Churn']== True)]
     State  Account length  ...  Customer service calls Churn
10      IN              65  ...                     4.0  True
15      NY             161  ...                     4.0  True
21      CO              77  ...                     5.0  True
33      AZ              12  ...                     1.0  True
48      ID             119  ...                     5.0  True
...    ...             ...  ...                     ...   ...
3280    AR              76  ...                     4.0  True
3287    KS             170  ...                     4.0  True
3301    CA              84  ...                     0.0  True
3322    MD              62  ...                     4.0  True
3323    IN             117  ...                     5.0  True

[346 rows x 20 columns]
df.iloc[14]
State                        IA
Account length               62
Area code                   415
International plan           No
Voice mail plan              No
Number vmail messages         0
Total day minutes           NaN
Total day calls             NaN
Total day charge            NaN
Total eve minutes         307.2
Total eve calls            76.0
Total eve charge          26.11
Total night minutes       203.0
Total night calls          99.0
Total night charge         9.14
Total intl minutes         13.1
Total intl calls              6
Total intl charge          3.54
Customer service calls      4.0
Churn                     False
Name: 14, dtype: object
df.iloc[14,0]
'IA'
df.iloc[14,-1]
False
df.iloc[22:33]
   State  Account length  ...  Customer service calls  Churn
22    AZ             130  ...                     0.0    NaN
23    SC             111  ...                     2.0  False
24    VA             132  ...                     0.0  False
25    NE             174  ...                     3.0  False
26    WY              57  ...                     0.0  False
27    MT              54  ...                     3.0  False
28    MO              20  ...                     0.0  False
29    HI              49  ...                     1.0    NaN
30    IL             142  ...                     2.0  False
31    NH              75  ...                     1.0  False
32    LA             172  ...                     3.0  False

[11 rows x 20 columns]
state = df.copy()
state.set_index('State', inplace=True)
state.head()
       Account length  Area code  ... Customer service calls  Churn
State                             ...                              
KS                128        415  ...                    1.0  False
OH                107        415  ...                    1.0  False
NJ                137        415  ...                    0.0  False
OH                 84        408  ...                    2.0  False
OK                 75        415  ...                    3.0  False

[5 rows x 19 columns]
df.isnull().sum()
State                      0
Account length             0
Area code                  0
International plan         0
Voice mail plan            0
Number vmail messages      0
Total day minutes         10
Total day calls           10
Total day charge          18
Total eve minutes          9
Total eve calls            8
Total eve charge           0
Total night minutes        0
Total night calls          1
Total night charge         0
Total intl minutes         0
Total intl calls           0
Total intl charge          5
Customer service calls     5
Churn                      8
dtype: int64
df.dropna(inplace=True)
df.isnull().sum()
State                     0
Account length            0
Area code                 0
International plan        0
Voice mail plan           0
Number vmail messages     0
Total day minutes         0
Total day calls           0
Total day charge          0
Total eve minutes         0
Total eve calls           0
Total eve charge          0
Total night minutes       0
Total night calls         0
Total night charge        0
Total intl minutes        0
Total intl calls          0
Total intl charge         0
Customer service calls    0
Churn                     0
dtype: int64
df.drop('Area code', axis=1)
     State  Account length  ... Customer service calls  Churn
0       KS             128  ...                    1.0  False
1       OH             107  ...                    1.0  False
2       NJ             137  ...                    0.0  False
3       OH              84  ...                    2.0  False
4       OK              75  ...                    3.0  False
...    ...             ...  ...                    ...    ...
3328    AZ             192  ...                    2.0  False
3329    WV              68  ...                    3.0  False
3330    RI              28  ...                    2.0  False
3331    CT             184  ...                    2.0  False
3332    TN              74  ...                    0.0  False

[3307 rows x 19 columns]
df['New Column'] = df['Total night minutes'] + df['Total int1 minutes']
Traceback (most recent call last):
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/indexes/base.py", line 3641, in get_loc
    return self._engine.get_loc(casted_key)
  File "pandas/_libs/index.pyx", line 168, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 197, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7668, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7676, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'Total int1 minutes'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    df['New Column'] = df['Total night minutes'] + df['Total int1 minutes']
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/frame.py", line 4378, in __getitem__
    indexer = self.columns.get_loc(key)
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/indexes/base.py", line 3648, in get_loc
    raise KeyError(key) from err
KeyError: 'Total int1 minutes'
df['New Column'] = df['Total night minutes'] + df['Total intl minutes']
df.head()
  State  Account length  Area code  ... Customer service calls  Churn  New Column
0    KS             128        415  ...                    1.0  False       254.7
1    OH             107        415  ...                    1.0  False       268.1
2    NJ             137        415  ...                    0.0  False       174.8
3    OH              84        408  ...                    2.0  False       203.5
4    OK              75        415  ...                    3.0  False       197.0

[5 rows x 21 columns]
df['New Column'] = 100
df.head()
  State  Account length  Area code  ... Customer service calls  Churn  New Column
0    KS             128        415  ...                    1.0  False         100
1    OH             107        415  ...                    1.0  False         100
2    NJ             137        415  ...                    0.0  False         100
3    OH              84        408  ...                    2.0  False         100
4    OK              75        415  ...                    3.0  False         100

[5 rows x 21 columns]
df.iloc[0,-1] = 10
df.head()
  State  Account length  Area code  ... Customer service calls  Churn  New Column
0    KS             128        415  ...                    1.0  False          10
1    OH             107        415  ...                    1.0  False         100
2    NJ             137        415  ...                    0.0  False         100
3    OH              84        408  ...                    2.0  False         100
4    OK              75        415  ...                    3.0  False         100

[5 rows x 21 columns]
>>> df['Churn Binary'] = df['Churn'].apply(lamda x: 1 if x==True else 0)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> df['Churn Binary'] = df['Churn'].apply(lambda x: 1 if x==True else 0)
>>> df.head()
  State  Account length  Area code  ...  Churn New Column  Churn Binary
0    KS             128        415  ...  False         10             0
1    OH             107        415  ...  False        100             0
2    NJ             137        415  ...  False        100             0
3    OH              84        408  ...  False        100             0
4    OK              75        415  ...  False        100             0

[5 rows x 22 columns]
>>> df[df['Churn']==True].head()
   State  Account length  Area code  ... Churn New Column  Churn Binary
10    IN              65        415  ...  True        100             1
41    MD             135        408  ...  True        100             1
48    ID             119        415  ...  True        100             1
54    WY              87        415  ...  True        100             1
57    CO             121        408  ...  True        100             1

[5 rows x 22 columns]
>>> df.to_csv['output.csv']
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    df.to_csv['output.csv']
TypeError: 'method' object is not subscriptable
>>> df.to_csv('output.csv')
>>> df.to_json()


... 
... 
>>> df.to_html()

