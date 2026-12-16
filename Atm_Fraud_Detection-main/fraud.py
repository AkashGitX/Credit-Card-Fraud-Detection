# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# %%
card = pd.read_csv('C:\Users\Windows\Credit_Card_Fraud_Detection\fraudTrain.csv')

# %%
df=pd.DataFrame(card)
df.head()

# %%
df.info()

# %%
df.dtypes

# %%
df["first"].head() #first name of the person

# %%
df["merchant"].head()


# %%
df["is_fraud"].value_counts()

# %%
import matplotlib.pyplot as plt
plt.figure(figsize=(16,8))
sns.displot(df['state'],height=8,aspect=2)
plt.show()

# %%
sns.barplot(x='gender',y='is_fraud',data=df)

# %%
df = df.drop(df.select_dtypes(include=['object']).columns, axis=1)
df.info()

# %%
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# %%
predictors=df.drop("is_fraud",axis=1)
target=df['is_fraud']
X_train , X_test , Y_train , Y_test = train_test_split(predictors,target,test_size=0.20)

# %%
"""
# Decision Tree
"""

# %%
classifier= DecisionTreeClassifier() #instance
classifier.fit(X_train,Y_train) #fit does training of dataset
Y_pred=classifier.predict(X_test) #does the prediction
score=round(accuracy_score(Y_pred,Y_test)*100,2) #accuracy upto two decimal points
print("Accuracy = ",str(score),"%") #prints accuracy

# %%
"""
# Logistic Regression
"""

# %%
lr=LogisticRegression()
lr.fit(X_train,Y_train)
Y_pred=lr.predict(X_test)
score=round(accuracy_score(Y_pred,Y_test)*100,2)
print("Accuracy = ",str(score),"%")

# %%
"""
# Random Forest
"""

# %%
rfc=RandomForestClassifier()
rfc.fit(X_train,Y_train)
Y_pred=rfc.predict(X_test)
score=round(accuracy_score(Y_pred,Y_test)*100,2)
print("Accuracy = ",str(score),"%")

# %%
