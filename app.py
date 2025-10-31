# app.py
# 🧮 New Era High School Lab — Recursive Power-Exponential Differentiation (RPE-Pro)
# Interactive symbolic engine using SymPy + Streamlit

import streamlit as st
import sympy as sp
import math

# ======================================
# Title & Header
# ======================================
st.set_page_config(page_title="Recursive Power-Exponential Differentiation", layout="wide")

st.title("🧮 Recursive Power-Exponential Differentiation Framework")
st.markdown("#### Developed by **Sir Brahmam Labs** — Symbolic Differentiation of Power Towers")
st.write("This Streamlit app demonstrates the recursive derivative relation from the paper *‘Recursive Power-Exponential Functions and Their Symbolic Differentiation’*.")

# ======================================
# Core Recursive Function
# ======================================

x = sp.Symbol('x', positive=True, real=True)

@st.cache_data
def recursive_power_exponential(k):
    """Return the symbolic expression fk(x) = x^(x^(...x)) with depth k."""
    if k == 1:
        return x
    return x ** recursive_power_exponential(k - 1)

@st.cache_data
def recursive_derivative(k):
    """Compute derivative f'_k(x) recursively using the formula:
       f'_k(x) = f_k(x) * [ f'_(k−1)(x) * ln(x) + f_(k−1)(x)/x ]"""
    if k == 1:
        return sp.diff(x, x)
    f_prev = recursive_power_exponential(k - 1)
    f_prev_der = recursive_derivative(k - 1)
    f_k = x ** f_prev
    return sp.simplify(f_k * (f_prev_der * sp.log(x) + f_prev / x))

# ======================================
# User Input
# ======================================
st.sidebar.header("🔢 Input Parameters")
depth = st.sidebar.slider("Select recursion depth (k):", 1, 6, 3)
show_steps = st.sidebar.checkbox("Show step-by-step explanation", value=True)
numeric_value = st.sidebar.number_input("Evaluate at x =", min_value=0.1, max_value=10.0, value=2.0, step=0.1)

# ======================================
# Computation
# ======================================
f_expr = recursive_power_exponential(depth)
f_deriv = recursive_derivative(depth)

st.latex(f"f_{{{depth}}}(x) = {sp.latex(f_expr)}")
st.latex(f"f'_{{{depth}}}(x) = {sp.latex(f_deriv)}")

# ======================================
# Numeric Evaluation
# ======================================
try:
    f_val = float(f_expr.subs(x, numeric_value))
    f_deriv_val = float(f_deriv.subs(x, numeric_value))
    st.success(f"At x = {numeric_value}:  fₖ(x) = {f_val:.4e},   fₖ'(x) = {f_deriv_val:.4e}")
except OverflowError:
    st.warning("⚠️ Values too large to compute numerically at this depth.")

# ======================================
# Optional Explanation
# ======================================
if show_steps:
    st.markdown("### 🧩 Recursive Rule Explanation")
    st.latex(r"f_k(x) = x^{f_{k-1}(x)}")
    st.latex(r"f'_k(x) = f_k(x) \left[f'_{k-1}(x)\ln(x) + \frac{f_{k-1}(x)}{x}\right]")
    st.write("""
    Each level builds upon the derivative of the previous tower:
    - Uses logarithmic differentiation  
    - Applies the chain rule iteratively  
    - Scales efficiently to large recursion depths
    """)

st.markdown("---")
st.markdown("© 2025 Sir Brahmam Labs | Mathematical AI Division")
