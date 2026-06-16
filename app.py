import streamlit as st
import math

# Page Config
st.set_page_config(
    page_title="EngineerCalc Pro",
    page_icon="🧮",
    layout="wide"
)

# Sidebar
st.sidebar.title("🧮 EngineerCalc Pro")

page = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Scientific Calculator",
        "Matrix Operations",
        "Statistics",
        "Formula Solver",
        "Graph Plotter"
    ]
)

# Home Page
if page == "Home":

    st.title("🧮 EngineerCalc Pro")

    st.subheader("The Ultimate Engineering Calculator")

    st.write("""
    Welcome to EngineerCalc Pro.

    Features:
    - Scientific Calculator
    - Matrix Operations
    - Statistics Calculator
    - Formula Solver
    - Graph Plotter
    """)

# Scientific Calculator
elif page == "Scientific Calculator":

    st.header("Scientific Calculator")

    operation = st.selectbox(
        "Choose Operation",
        [
            "sin",
            "cos",
            "tan",
            "log10",
            "ln",
            "square root",
            "power (x^y)",
            "e^x",
            "factorial"
        ]
    )

    number = st.number_input(
        "Enter Number",
        value=1.0
    )

    if operation == "power (x^y)":
        exponent = st.number_input(
            "Enter Power",
            value=2.0
        )

    if st.button("Calculate"):

        if operation == "sin":
            result = math.sin(math.radians(number))

        elif operation == "cos":
            result = math.cos(math.radians(number))

        elif operation == "tan":
            result = math.tan(math.radians(number))

        elif operation == "log10":
            result = math.log10(number)

        elif operation == "ln":
            result = math.log(number)

        elif operation == "square root":
            result = math.sqrt(number)

        elif operation == "power (x^y)":
            result = math.pow(number, exponent)

        elif operation == "e^x":
            result = math.exp(number)

        elif operation == "factorial":
            result = math.factorial(int(number))

        st.success(f"Answer: {round(result, 6)}")

# Matrix Operations
elif page == "Matrix Operations":

    st.header("Matrix Operations")
    st.write("Coming soon...")

# Statistics
elif page == "Statistics":

    st.header("Statistics")
    st.write("Coming soon...")

# Formula Solver
elif page == "Formula Solver":

    st.header("Formula Solver")
    st.write("Coming soon...")

# Graph Plotter
elif page == "Graph Plotter":

    st.header("Graph Plotter")
    st.write("Coming soon...")