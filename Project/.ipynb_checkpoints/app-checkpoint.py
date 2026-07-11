# import streamlit as st

# st.set_page_config(page_title="Claude AI Practice", page_icon="🤖")

# st.title("🤖 Claude AI Practice App")

# name = st.text_input("Enter your name")

# if st.button("Greet Me"):
#     if name:
#         st.success(f"Hello, {name}! Welcome to your Claude AI practice project.")
#     else:
#         st.warning("Please enter your name.")

import streamlit as st
from datetime import datetime

# -----------------------------
# 1. PAGE CONFIG (must be first Streamlit command)
# -----------------------------
st.set_page_config(
    page_title="Claude AI Practice",
    page_icon="🤖",
    layout="centered",          # keeps content nicely centered
    initial_sidebar_state="expanded"  # sidebar open by default
)

# -----------------------------
# 2. SESSION STATE SETUP
# We use session_state to "remember" the name box value
# so that the Reset button can clear it.
# -----------------------------
if "name" not in st.session_state:
    st.session_state.name = ""

def reset_app():
    """Clears the name input when Reset is clicked."""
    st.session_state.name = ""

# -----------------------------
# 3. SIDEBAR
# Anything inside st.sidebar shows up in the left panel.
# -----------------------------
with st.sidebar:
    st.header("ℹ️ About this App")
    st.write(
        "This is a simple practice app built with **Streamlit**. "
        "It greets you by name and shows the current date & time."
    )
    st.markdown("---")
    st.subheader("🕒 Current Date & Time")
    now = datetime.now()
    st.write(now.strftime("%A, %d %B %Y"))
    st.write(now.strftime("%I:%M:%S %p"))
    st.markdown("---")
    st.caption("Built while learning Python + Streamlit 🚀")

# -----------------------------
# 4. MAIN PAGE HEADER
# -----------------------------
st.title("🤖 Claude AI Practice App")
st.markdown("Welcome! Enter your name below and click **Greet Me**.")
st.divider()  # a thin horizontal line for visual separation

# -----------------------------
# 5. NAME INPUT (linked to session_state so Reset can clear it)
# -----------------------------
st.session_state.name = st.text_input(
    "Enter your name",
    value=st.session_state.name,
    placeholder="e.g. Priya"
)

# -----------------------------
# 6. BUTTONS SIDE BY SIDE (Greet + Reset)
# st.columns lets us place buttons next to each other
# instead of stacked on top of one another.
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    greet_clicked = st.button("👋 Greet Me", use_container_width=True)

with col2:
    st.button("🔄 Reset", on_click=reset_app, use_container_width=True)

# -----------------------------
# 7. GREETING LOGIC
# -----------------------------
if greet_clicked:
    if st.session_state.name:
        st.success(f"Hello, {st.session_state.name}! Welcome to your Claude AI practice project.")
        st.balloons()  # a fun little animation as a reward
    else:
        st.warning("Please enter your name.")

# -----------------------------
# 8. FOOTER
# A horizontal line + small centered text at the bottom of the page.
# -----------------------------
st.divider()
st.markdown(
    "<p style='text-align: center; color: gray; font-size: 0.85em;'>"
    "Made with ❤️ using Streamlit | Claude AI Practice App © 2026"
    "</p>",
    unsafe_allow_html=True
)