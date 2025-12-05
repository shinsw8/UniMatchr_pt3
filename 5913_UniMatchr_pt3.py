# UniMatchr: Find Your Next Higher Ed Match ;)
## By: Stephanie Shin and Lika Davtian

# Part 3 - List of Matches Page

# importing necessary libraries
import pandas as pd
import numpy as np
import matplotlib as plt
import streamlit as st

st.title("This is what you've been waiting for.. :revolving_hearts:")
st.header("Here are your list of matches! They've been waiting for you :kiss: :kissing_smiling_eyes:")
st.write("Are you ready for the big reveal?")


st.title("Your UniMatches :open_book: :books:")
st.subheader("Heyyy :wave: Here are the institutions that you liked, and that liked YOU :heart_eyes_cat:")

# List of matches (table of institutions)
schools = {
    "University of Pennsylvania": "https://www.upenn.edu/",
    "Harvard University": "https://www.harvard.edu/",
    "University of California Los Angeles (UCLA)": "https://www.ucla.edu/",
    "Princeton University": "https://www.princeton.edu/",
    "University of Utah": "https://www.utah.edu/",
    "Pennsylvania State University": "https://www.psu.edu/",
    "Massachusettes Institute of Technology (MIT)": "https://www.mit.edu/",
    "Yale University": "https://www.yale.edu/",
    "John Hopkins University": "https://www.jhu.edu/"
}

# Styling for nicer table
st.markdown("""
<style>
.table-style {
    border-collapse: collapse;
    width: 60%;
}
.table-style td {
    border: 1px solid #cccccc;
    padding: 12px;
    text-align: left;
    font-size: 18px;
}
.table-style tr:nth-child(even) {
    background-color: #f2f2f2;
}
.table-style tr:hover {
    background-color: #e6f7ff;
}
</style>
""", unsafe_allow_html=True)

# List of matches in a table format. Names of institutions are clickable links that take the user to the institutions' main website page
table_html = "<table class='table-style'>"

for name, link in schools.items():
    table_html += f"<tr><td><a href='{link}' target='_blank'>{name}</a></td></tr>"

table_html += "</table>"

st.markdown(table_html, unsafe_allow_html=True)


st.write("Click on the institution names to learn more about them. Aren't you curious about what they have to offer? :see_no_evil:")

# In order for this to work, we need to create multiple .py files according to the number of pages we want. 
# Then we can link each page, or separate files, with our button feature to switch between pages.
if st.button("Back to Home"):
    st.switch_page("app.py") 