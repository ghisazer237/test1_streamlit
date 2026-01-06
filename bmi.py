import streamlit as st
import pandas as pd
st.title('Body Mass Index (BMI) Calculator')
st.markdown('---')
st.write('Enter your weight and height to calculate your BMI.')
weight = st.number_input('Weight (kg)', min_value=1.0, max_value=300.0, value=70.0, step=0.1)
height = st.radio('select your height format:',('cm','m','ft'))



if height == 'cm':
    height_cm = st.number_input('Height (cm)', min_value=30.0, max_value=250.0, value=170.0, step=0.1)
    height_m = height_cm / 100
elif height == 'm':
    height_m = st.number_input('Height (m)', min_value=0.5, max_value=2.5, value=1.7, step=0.01)
else:
    height_ft = st.number_input('Height (ft)', min_value=1.0, max_value=8.0, value=5.5, step=0.1)
    height_m = height_ft * 0.3048
    
    
    
if st.button('Calculate BMI'):
    bmi = weight / (height_m ** 2)
    bmi = round(bmi, 2)
    st.write(f'Your BMI is: **{bmi}**')
    if bmi < 16:
        st.error('Severe Thinness: Please consult a healthcare provider urgently.')
    elif 16 <= bmi < 17:
        st.warning('Moderate Thinness: Consider consulting a healthcare provider.')
    elif 17 <= bmi < 18.5:
        st.warning('Mild Thinness: You are underweight. Consider advice from a healthcare provider.')
    elif 18.5 <= bmi < 25:
        st.success('Normal: You have a healthy weight. Keep it up!')
    elif 25 <= bmi < 30:
        st.warning('Overweight: Consider a balanced diet and regular exercise.')
    elif 30 <= bmi < 35:
        st.error('Obese Class I: It is advisable to consult a healthcare provider.')
    elif 35 <= bmi < 40:
        st.error('Obese Class II: Please consult a healthcare provider for guidance.')
    else:
        st.error('Obese Class III (Morbid): Immediate medical attention is recommended.')
    st.markdown('---')