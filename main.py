# pip install streamlit numpy sciklit-learn
# pthon -m streamlit run main.py

import pickle
import streamlit as st
import numpy as np

st.title("Flower Classification App")

with open("model.pkl", "rb") as f:
    lr_model = pickle.load(f)

sl = st.slider("Insert a sepal length", 0, 10, 20)
sw = st.slider("Insert a sepal width", 1, 20, 40)
pl = st.slider("Insert a petal length", 2, 40, 100)
pw = st.slider("Insert a petal width", 3, 80, 200)

if st.button("predict"):
    pred = lr_model.predict(np.array([[sl, sw, pl, pw]]))
    st.write(f"The predicted class is {pred[0]}")