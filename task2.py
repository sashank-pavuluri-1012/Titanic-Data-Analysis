import pandas as pd
import plotly.express as px

df = pd.read_csv("D:/python files/Titanic-Dataset.csv")

df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
df = df.drop(['Cabin'], axis=1, errors='ignore')

df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
df['Title'] = df['Name'].str.extract(r' ([A-Za-z]+)\.', expand=False)

fig = px.histogram(df, x='Survived', color='Survived')
fig.show()

fig = px.histogram(df, x='Sex', color='Survived', barmode='group')
fig.show()

fig = px.histogram(df, x='Pclass', color='Survived', barmode='group')
fig.show()

fig = px.histogram(df, x='Age', nbins=30)
fig.show()

fig = px.box(df, x='Survived', y='Age')
fig.show()

corr = df.corr(numeric_only=True)
fig = px.imshow(corr, text_auto=True)
fig.show()
