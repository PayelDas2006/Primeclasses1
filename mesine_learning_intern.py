# start linear regression
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,mean_squared_error,mean_absolute_error
import numpy as np
from sklearn.linear_model import Ridge,Lasso
from sklearn.linear_model import ElasticNet
df=pd.read_csv("Studentperformance.csv")
print(df)
print(df.head(10))
print(df.tail(10))
print(df.shape)
df3=df.select_dtypes(include=["int64","float64"])
print(df3)
print(df.columns.tolist())
print(df3.columns.tolist())
print(df.isnull().sum())
X=df.drop(columns=["Exam_Score"])
Y=df["Exam_Score"]
X_encoded=pd.get_dummies(X, drop_first=True,dtype=int)
X_train,X_test,Y_train,Y_test=train_test_split(X_encoded,Y,test_size=0.3,random_state=42)
lr=LinearRegression()
lr.fit(X_train,Y_train)

Y_pred=lr.predict(X_test)
print("Actual value:",Y_test[:5])
print("Predicted value:",Y_pred[:5])
print("R2:",round(r2_score(Y_test,Y_pred),4))
print("Mse:",round(mean_squared_error(Y_test,Y_pred),4))
print("MAE:",round(mean_absolute_error(Y_test,Y_pred),4))
print("RMSE:",round(np.sqrt(mean_squared_error(Y_test,Y_pred)),4))
# feature engineering
de_df=df.copy()
de_df["Study_Attendance"]=de_df["Hours_Studied"]*de_df["Attendance"]
de_df["Active_Hours"]=de_df["Hours_Studied"]+de_df["Sleep_Hours"]
X_num=de_df.drop(columns=["Exam_Score"])
Y_num=de_df["Exam_Score"]
X_encoded_num=pd.get_dummies(X_num, drop_first=True,dtype=int)
X_train,X_test,Y_train,Y_test=train_test_split(X_encoded_num,Y,test_size=0.3,random_state=42)
lr2=LinearRegression()
lr2.fit(X_train,Y_train)
Y_pred_num=lr2.predict(X_test)
print("Linear R2:",round(r2_score(Y_test,Y_pred_num),4))
ridge=Ridge(alpha=1.0)
ridge.fit(X_train,Y_train)
ridge_pred=ridge.predict(X_test)
print("R2 score:",round(r2_score(Y_test,ridge_pred),4))
lasso=Lasso(alpha=0.05)
lasso.fit(X_train,Y_train)
lasso_pred=lasso.predict(X_test)
print("R2 score:",round(r2_score(Y_test,lasso_pred),4))
