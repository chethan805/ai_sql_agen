import streamlit as st
import pandas as pd

from db import csv_to_sqlite
from agent import create_agent, run_query
from utils import generate_chart

st.title("📊 AI SQL Data Analyst Agent")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    engine, df = csv_to_sqlite(uploaded_file)

    st.subheader("📄 Data Preview")
    st.dataframe(df.head())

    question = st.text_input("Ask a question")

    if st.button("Run Query"):
        agent = create_agent(engine)

        answer, sql_query = run_query(agent, question)

        st.subheader("✅ Answer")
        st.write(answer)

        st.subheader("🧠 SQL Query")
        st.code(sql_query)

        try:
            result_df = pd.read_sql(sql_query, engine)

            chart = generate_chart(result_df)

            if chart:
                st.pyplot(chart)
            else:
                st.write(result_df)

        except Exception as e:
            st.error(str(e))