import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Simple Data Dashboard")
uploaded_file = st.file_uploader("Choose a csv file",type="csv")

if uploaded_file is not None:
    #st.write("File uploaded...")
    df = pd.read_csv(uploaded_file)
    st.subheader("Data Preview")
    st.write(df.head())

    st.subheader("Data Summary")
    st.write(df.describe())

    st.subheader("Filter Data")
    col = df.columns.tolist()
    selected_col = st.selectbox("select colunms to filter bye",col)
    unique_val=df[selected_col].unique()
    selected_val = st.selectbox("Select value ",unique_val)
    filtered_df = df[df[selected_col]==selected_val]
    st.write(filtered_df)

    st.subheader("Plot Data")
    x_column = st.selectbox('select x-axis col ',col)
    y_column = st.selectbox("select y-axis ",col)
    
    if st.button("Generate Plot"):
        st.line_chart(filtered_df.set_index(x_column)[y_column])
else:
    st.write("Waiting on file upload")