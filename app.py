"""Good Genes: shows my pre-built DNA traits dashboard.

This app holds no DNA data. good-genes.html was built once on my own PC (with builder.html
or build.py) and contains only trait labels, rsIDs and SNPedia links, never genotype letters.
"""
from pathlib import Path
import re

import streamlit as st

st.set_page_config(page_title="Good Genes", page_icon="🧬", layout="wide")

# Edge-to-edge black page: hide Streamlit's padding, header and footer.
st.markdown("""
<style>
  .block-container {padding: 0 !important; max-width: 100% !important;}
  header, footer, #MainMenu {visibility: hidden; height: 0;}
  .stApp {background: #000;}
  iframe {display: block;}
</style>
""", unsafe_allow_html=True)

page = Path(__file__).parent / "good-genes.html"
if not page.exists():
    st.error("good-genes.html is missing. Build it on your PC with builder.html, then add it next to app.py.")
    st.stop()

html = page.read_text(encoding="utf-8")
# Safety net: never serve a page that contains genotype letters like T;T.
if re.search(r"\b[ACGT];[ACGT]\b", html):
    st.error("good-genes.html contains genotype letters, so it won't be shown. Rebuild it without --show-genotypes.")
    st.stop()

# Our own page, built on my PC, so it is trusted HTML. Height follows the content.
st.iframe(html, height="content")
