import pandas as pd

file = ('Access_to_Care_Dataset.csv')
df = pd.read_csv(file)

df['SUBTOPIC'] = df['SUBTOPIC'].fillna('None')
df = df.dropna(subset=['ESTIMATE'])
print(df['ESTIMATE'].isnull().sum())
df = df.dropna(subset=['ESTIMATE_LCI'])
print(df['ESTIMATE_LCI'].isnull().sum())
df = df.dropna(subset=['ESTIMATE_UCI'])
print(df['ESTIMATE_UCI'].isnull().sum())
print(df)
df['FLAG'] = df['FLAG'].fillna('Reliable')
df['NESTING_LABEL'] = df['NESTING_LABEL'].fillna('None')
df['NESTING_LABEL_ID'] = df['NESTING_LABEL_ID'].fillna(0)
df.to_csv('Access_to_Care_Dataset.csv', index=False)


