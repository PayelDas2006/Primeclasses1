
# train csv analysis

import pandas as pd

from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import r2_score,mean_squared_error,mean_absolute_error,accuracy_score,f1_score,classification_report,confusion_matrix,precision_score,recall_score
import numpy as np
from sklearn.linear_model import Ridge,Lasso,LassoCV,RidgeCV
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier
df=pd.read_csv("Metro_Interstate_Traffic_Volume.csv")
print(df)
print(df.head(10))
print(df.tail(10))
df["holiday"]=df["holiday"].replace("None",np.nan)
print("Before drop:",df.shape)
print("count duplicate rows:",df.duplicated().sum())
df=df.drop_duplicates().reset_index(drop=True)
print("After drop:",df.shape)
df["date_time"]=pd.to_datetime(df["date_time"])
print(df)
df=df.sort_values("date_time").reset_index(drop=True)
df["hour"]=df["date_time"].dt.hour
df["dayofweek"]=df["date_time"].dt.dayofweek
df["month"]=df["date_time"].dt.month
df_encoded=pd.get_dummies(df.drop(columns=["date_time"]),columns=["holiday","weather_main","weather_description"],drop_first=True,dtype=int)
X=df_encoded.drop(columns=["traffic_volume"])
Y=df_encoded["traffic_volume"]
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.3,random_state=42)
model=LinearRegression()
model.fit(X_train,Y_train)
Y_pred=model.predict(X_test)
print(Y_pred[:5])
print("R2 square:",round(r2_score(Y_test,Y_pred),4))
print("mse square:",round(mean_squared_error(Y_test,Y_pred),4))
print("rmse square:",round(np.sqrt(mean_squared_error(Y_test,Y_pred)),4))
print("mean absolute error:",round(mean_absolute_error(Y_test,Y_pred),4))
# r2=r2_score(Y_test,Y_pred)
# n=len(Y_test)
# p=X_test.shape[1]
# adj_r2=1-(1-r2)*(n-1)/(n-p-1)
# print("Adjusted r2:",adj_r2)
# alpha=[0.001,0.1,0.2,0.3,0.5,1,2,10]
# for a in alpha:
#     ridge=Ridge(a)
#     ridge.fit(X_train,Y_train)
#     Y_pred=ridge.predict(X_test)
#     train_r2=r2_score(Y_train,model.predict(X_train))
#     test_r2=r2_score(Y_test,model.predict(X_test))
#     print(f"r2_score for {a}in  ridge r2_square:",r2_score(Y_pred,Y_test))
#     print(f"alpha={a<6}|Train r2:{train_r2}-{test_r2}:",train_r2-test_r2)




# for a in alpha:
#     lasso=Lasso(a,max_iter=1000)
#     lasso.fit(X_train,Y_train)
#     Y_pred=ridge.predict(X_test)
#     train_r2=r2_score(Y_train,model.predict(X_train))
#     test_r2=r2_score(Y_test,model.predict(X_test))
#     print(f"r2_score for lasso {a} in lasso r2_square:",r2_score(Y_pred,Y_test))
#     print(f"alpha={a<6}|Train r2:{train_r2}-{test_r2}:",train_r2-test_r2)
# ridge_cv=RidgeCV(alphas=alpha,cv=5)
# ridge_cv.fit(X_train,Y_train)
# print("best value for alpha=",ridge_cv.alpha_)
# print("Ridgecv test r2:",round(r2_score(Y_test,Y_pred)))
# lasso_cv=LassoCV(alphas=alpha,cv=5,max_iter=1000,random_state=42)
# lasso_cv.fit(X_train,Y_train)
# print("Best value for alpha:",lasso_cv.alpha_)
# print("Ridgecv test r2:",round(r2_score(Y_test,Y_pred),4))
# l1=LogisticRegression()
# l1.fit(X_train,Y_train)
# l1.pred=l1.predict(X_test)
# scaler=StandardScaler()

# Y_predict=scaler.fit_transform(X_train)
# Y_test=scaler.fit(X_test)
# print("accuracy score:",accuracy_score(Y_predict,Y_test))
# print("precision  score:",precision_score(Y_predict,Y_test))

l1=LogisticRegression()
l1.fit(X_train,Y_train)
l1.pred=l1.predict(X_test)
print("Accuracy score:",round(accuracy_score(Y_test,Y_pred),4))
print("recall score:",round(recall_score(Y_test,Y_pred,average="weighted",zero_division=0),4))
print("f1 score:",round(f1_score(Y_test,Y_pred,average="weighted",zero_division=0),4))
print("classfication report:",round(classification_report(Y_test,Y_pred,average="weighted",zero_division=0),4))
nb=GaussianNB()
nb.fit(X_train,Y_train)
nb_pred=nb.predict(X_test)
print("Accuracy score:",round(accuracy_score(Y_pred,Y_test),4))
print("precision score:",round(precision_score(Y_pred,Y_test,average="weighted",zero_division=0),4))
print("f1_score:",round(f1_score(Y_pred,Y_test,average="weighted",zero_division=0),4))
knn=KNeighborsClassifier(n_neighbors=7)
knn.fit(X_train,Y_train)
Y_pred_knn=knn.predict(X_test)

print("Knn ")
print("Accuracy score:",accuracy_score(Y_pred,Y_test))
print("f1 score:",f1_score(Y_pred,Y_test,average="weighted",zero_division=0))
print("recall score:",recall_score(Y_pred,Y_test,average="weighted",zero_division=0))

knn=KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train,Y_train)
Y_pred_knn=knn.predict(X_test)

print("Knn ")
print("Accuracy score:",accuracy_score(Y_pred,Y_test))
print("f1 score:",f1_score(Y_pred,Y_test,average="weighted",zero_division=0))
print("recall score:",recall_score(Y_pred,Y_test,average="weighted",zero_division=0))

knn=KNeighborsClassifier(n_neighbors=9)
knn.fit(X_train,Y_train)
Y_pred_knn=knn.predict(X_test)
print("Accuracy score:",accuracy_score(Y_pred,Y_test))
print("f1 score:",f1_score(Y_pred,Y_test,average="weighted",zero_division=0))
print("recall score:",recall_score(Y_pred,Y_test,average="weighted",zero_division=0))
# pipe_knn=Pipeline([
#     ("scaler",StandardScaler()),
#     ("knn",KNeighborsClassifier())
# ])
# grid_knn=GridSearchCV(
#     estimator=pipe_knn,
#     CV=5,
#     param_grid={"n_neighbors:",[3,5,7,9,11]},
#     scoring="f1"
# )
# grid_knn.fit(X_train,Y_train)
# print("best params:",grid_knn.best_params_)








