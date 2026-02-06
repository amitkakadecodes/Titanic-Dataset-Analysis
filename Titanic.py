import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
dataframe = pd.read_csv('train.csv')
#print(dataframe)

#1. Display top rows of the dataset
#print(dataframe.head(5))


#2. Check last 3 rows of the dataset
#print(dataframe.tail(3))


#3.Find shape of dataset.
'''
#print(dataframe.shape)
print('Number of Rows', dataframe.shape[0])
print('Number of Columns', dataframe.shape[1])
'''

#4. Get information about dataset
#print(dataframe.info())


#5. Get overall statistics about the dataframe
#print(dataframe.describe(include='all'))


#6. Data filtering
'''
#print(dataframe.columns)
#data = dataframe[['Name', 'Age']]
#print(data)

#data = dataframe['Sex']=='male'
#print(sum(data))

#data = dataframe[dataframe['Sex']=='male']
#print(data.head())

#print(dataframe.columns)

#data = dataframe['Survived']==1
#print(sum(data))

data = dataframe[dataframe['Survived']==1]
print(data)
'''


#7. Check Null values in the dataset
#print(dataframe.isnull().sum())


#8. Drop the columns
dataframe.drop('Cabin',axis=1,inplace=True)
#print(dataframe.isnull().sum())



#9. Handle missing values

#print(dataframe['Embarked'].mode())

dataframe['Embarked'] = dataframe['Embarked'].fillna('S')
#print(dataframe.isnull().sum())


dataframe['Age'] = dataframe['Age'].fillna(dataframe['Age'].mean())
#print(dataframe.isnull().sum())



#10. Categorical data encoding 
#print(dataframe['Sex'])

dataframe['Gender'] = dataframe['Sex'].map({'male':1, 'female':0})
#print(dataframe['Gender'])

#print(dataframe.head(1))

x=dataframe['Sex'].map({'male':1, 'female':0})
dataset = dataframe.insert(5,'Gender_New',x)

#print(dataframe.columns)

#print(dataframe['Embarked'].unique())

data1 = pd.get_dummies(dataframe, columns=['Embarked'], dtype=int, drop_first=True)
#print(data1.head(1))


#11. What is univariate analysis?
#print(dataframe.columns)

#i) How many people survived and how many died?
#print(dataframe['Survived'].value_counts())
sns.countplot(dataframe['Survived'])
plt.show()

#ii) Passangers in first, second and thired class?
#print(dataframe['Pclass'].value_counts())


#iii) Number of males and females
#print(dataframe['Sex'].value_counts())


#12. Bivariate analsis
#i) How many better chances of survival
#print(dataframe.columns)

#13. Feature Engineering
#dataframe['Family_Size'] = dataframe['SibSp'] + dataframe['Parch']
#print(dataframe.head(1))

#dataframe['Fare_Per_Person'] = dataframe['Fare'] / (dataframe['Family_Size'] + 1)

#print(dataframe.head(1))