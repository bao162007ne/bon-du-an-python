import streamlit as st


def page(title, subtitle, number):
    st.set_page_config(page_title=title, page_icon="📊", layout="wide")
    st.markdown("""
    <style>
    .stApp {background:#f3f7fb; color:#172033;}
    [data-testid="stHeader"] {background:rgba(243,247,251,.9);}
    [data-testid="stMainBlockContainer"] {max-width:1180px; padding-top:2.7rem;}
    .project-hero {background:linear-gradient(135deg,#083b70,#0b79d0);color:white;padding:26px 30px;border-radius:18px;margin-bottom:18px;}
    .project-hero h1 {color:white;margin:6px 0 5px;padding:0;font-size:clamp(1.7rem,4vw,2.7rem);line-height:1.15;}
    .project-hero p {color:#e7f3ff;margin:8px 0 0;line-height:1.5;}
    .project-hero small {font-size:.74rem;font-weight:700;letter-spacing:.12em;color:#cfe6ff;}
    [data-testid="stMetric"] {background:white;border:1px solid #dce6ef;border-radius:14px;padding:16px;}
    [data-testid="stVerticalBlockBorderWrapper"] {border-radius:16px;}
    </style>
    """, unsafe_allow_html=True)
    st.markdown(f'<div class="project-hero"><small>LẬP TRÌNH PYTHON NÂNG CAO · {number}</small><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)
