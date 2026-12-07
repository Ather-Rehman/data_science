import streamlit as st
import pandas as pd
import numpy as np

st.title("practice streamlit")

name = st.text_input("Enter your name")
if name:
    st.write(f"Hello , {name}")

age = st.slider("select your age", 0, 100, 20)
st.write(f"your age is {age}")

options = ["python", "science", "ai", "cpp"]
sub = st.selectbox("choose your subject", options)
st.write(f"your choose {sub}")

data = {
    'id': [101, 102, 103, 104, 105],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Evan'],
    'department': ['Sales', 'Engineering', 'HR', 'Engineering', 'Sales'],
    'salary': [72000.50, 95000.00, 61000.75, 102000.00, np.nan],
    'join_date': pd.to_datetime(['2022-01-15', '2021-06-01', '2023-03-10', '2020-11-20', '2024-02-05']),
    'is_active': [True, True, False, True, True]
}

df = pd.DataFrame(data=data)
st.bar_chart(df, x="name", y="salary")

df.to_csv("dataFrame.csv", index=False)

dataFrameFile = st.file_uploader("Upload CSV file", type="csv")

if dataFrameFile:
  dataFrame = pd.read_csv(dataFrameFile) 
  st.write(dataFrame)


