import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Retirement Test", layout="wide")
st.title("✅ COMPATIBILITY TEST SUCCESSFUL")

st.success(f"Python version: {pd.__version__}")
st.success(f"Pandas version: {pd.__version__}")
st.success(f"Numpy version: {np.__version__}")

# Test plotly
fig = go.Figure(data=go.Bar(y=[1, 3, 2]))
st.plotly_chart(fig)

st.balloons()
