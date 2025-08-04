import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
import streamlit as st

# df=pd.read_csv("house_prices.csv")
# print(df)
# x=df.drop(['Price'],axis=True)#Independent values....
# y=df['Price']#Dependent............
# X_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
# model=LinearRegression()
# model.fit(X_train,y_train)

import joblib
# joblib.dump(model,"price.pkl")

model=joblib.load("price.pkl")
st.title("House Price Prediction 🏡")
area=st.number_input("enter the sqrt",min_value=100,max_value=1000)
bedroom=st.number_input("enter bedroom",min_value=1,max_value=5)
bathroom=st.number_input("enter bathroom",min_value=2,max_value=4)
if st.button("submit"):
    prediction=model.predict([[area,bedroom,bathroom]])
    st.success(f"the house price{prediction[0]:.2f}")