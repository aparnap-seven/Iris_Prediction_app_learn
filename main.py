import streamlit as st
import pickle
st.title(" Flower classification App!")

with open("model.pkl","rb") as f:
    lr_model = pickle.load(f)


sl = st.slider("Input the sepal length",0,10,1)
sw = st.slider("Input the sepal width",0,10,1)
pl = st.slider("Input the petal length",0,10,1)
pw = st.slider("Input the petal width",0,10,1)

if st.button('predict'):
    prediction = lr_model.predict([[sl,sw,pl,pw]])
    st.write("The predicted class is ",prediction[0])