import streamlit as st
st.title("BMI Calculator")
weight=st.number_input(
    label="enter your weight (kg):",min_value=10,max_value=200,step=10
    )
height=st.number_input(label="enter your height(m):",min_value=1,max_value=3,step=1)
if st.button("Caculator BMI"):
    bmi = weight / (height * height)
    st.write("your BMI:",bmi)
if bmi < 18.5:
    st.warning("underweight")
elif bmi < 25:
    st.success("normal weight")
elif bmi < 30:
    st.warning("overweight")
else:
    st.error("obesity")