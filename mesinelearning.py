import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import r2_score,mean_squared_error,mean_absolute_error,accuracy_score,f1_score,classification_report,confusion_matrix
import numpy as np
from sklearn.linear_model import Ridge,Lasso,LassoCV,RidgeCV

df=pd.read_csv("EatsTEDI_dataset-v2.csv")
print(df.head())
print(df.tail())
print(df.iloc[0:])
print(df.shape)

print(df.columns)
print(df.info())
print(df.describe())
print(df.dtypes)
print(df.isnull().sum().sum())
print(df.duplicated().sum())
print(df.nunique())
print(df["payment_method"].value_counts)
print(df.select_dtypes(include="number").columns)
df=df.drop_duplicates()
df
print(df.isnull().sum())



df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("Rp", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("\u00a0", "", regex=False)
    .str.replace(r"\s+", "", regex=True)
    .str.strip()
)
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")


df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

df = df.dropna(subset=["unit_price", "quantity"]).copy()
df["unit_price"] = df["unit_price"].astype(int)
df["quantity"] = df["quantity"].astype(int)

df["total_sales"] = df["unit_price"] * df["quantity"]
print(df[["product_name", "unit_price", "quantity", "total_sales"]].head(10))

print("Top 5 products")
print(df.groupby('product_name')["quantity"].sum().sort_values(ascending=False).head(5))
print(df.groupby('payment_method')["total_sales"].sum().sort_values(ascending=False).head(5))
df2=pd.get_dummies(df,columns=["product_name","payment_method"],drop_first=True,dtype=int)

print(df2)
df3=df2.drop(columns=["transaction_time","transaction_date","invoice_id"])
df4=df3.dropna()
print(df4)

df5=df4.select_dtypes(include=["int64","float64","int32","float32"])
print(df5)
df5["total_sales"]=df5["unit_price"]*df5["quantity"]
print(df5)
X=df5.drop(columns=["total_sales"])

Y=df5["total_sales"]
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.3,random_state=42)
model=LinearRegression()
model.fit(X_train,Y_train)
Y_pred=model.predict(X_test)
r2_square=r2_score(Y_test,Y_pred)
mse=mean_squared_error(Y_test,Y_pred)
rmse=np.sqrt(mse)
mae=mean_absolute_error(Y_test,Y_pred)
print("Actueal value:",Y_test[:5])
print("predicted value:",Y_pred[:5])
print("R2 square:",r2_square)
print("mean_squared_error:",mse)
print("mean_absolute_error:", mae)
print("rmse:",rmse)
alpha=[0.001,0.5,1,2,3,4,5]
for a in alpha:
    ridge=Ridge(a)
    model=ridge.fit(X_train,Y_train)
    pred_ridge=model.predict(X_test)
    r2=r2_score(Y_test,pred_ridge)
    print(f"Ridge alpha in  {a} R2 value is:",{r2}) 
alpha=[0.001,0.1,0.2,0.5,1,2,3,4,5]
for a in alpha:
    lasso=Lasso(a)
    model=lasso.fit(X_train,Y_train)
    pred_lasso=model.predict(X_test)
    r2=r2_score(Y_test,pred_lasso)
    print(f"lasso alpha in  {a} R2 value is:",{r2}) 
#   lassocv
alpha=[0.001,0.1,0.2,0.5,1,2,3,4,5]
lasso_cv=LassoCV(alphas=alpha,cv=5,max_iter=10000,random_state=42)
lasso_cv.fit(X_train,Y_train)
print("Best alpha=",lasso_cv.alpha_)
#   ridgecv 
alpha=[0.001,0.1,0.2,0.5,1,2,3,4,5]
Ridge_cv=RidgeCV(alphas=alpha,cv=5)
Ridge_cv.fit(X_train,Y_train)
print("Best alpha=",Ridge_cv.alpha_)
print("Ridge cv score:",r2_score(Y_test,pred_ridge))
baseline_model=LogisticRegression(max_iter=1000,random_state=42)
model=baseline_model.fit(X_train,Y_train)
base_pred=baseline_model.predict(X_test)
print("Baseline Accuracy:",round(accuracy_score(Y_test,base_pred),4))
print("Baseline F1:",round(f1_score(Y_test,base_pred,average="weighted",zero_division=0),4))
l1_model=LogisticRegression(C=1.0,slover="liblinear",max_iter=1000,random_state=42)
l1_model.fit(X_train,Y_train)
l1_pred=l1_model.predict(X_test)
print("l1 accuracy:",round(accuracy_score(Y_test,l1_pred),4))
print("l1 f1:",round(f1_score(Y_test,l1_pred,average="weighted",zero_division=0)))
l2_model=LogisticRegression(C=1.0,slover="liblinear",max_iter=1000,random_state=42)
l2_model.fit(X_train,Y_train)
l2_pred=l1_model.predict(X_test)
print("l2 accuracy:",round(accuracy_score(Y_test,l2_pred),4))
print("l2 f1:",round(f1_score(Y_test,l2_pred,average="weighted",zero_division=0),4))































