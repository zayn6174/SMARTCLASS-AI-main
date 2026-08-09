import streamlit as st
import textwrap

SMARTCLASS_LOGO_SVG = """<svg width="{size}" height="{size}" viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="248" height="248" rx="56" fill="#1C2428" stroke="#C9A464" stroke-width="3" stroke-opacity="0.55"/><g transform="translate(128,118)"><path d="M0 -46 L86 -6 L0 34 L-86 -6 Z" fill="#D4B483"/><path d="M0 -46 L86 -6 L0 34 L-86 -6 Z" fill="none" stroke="#C9A464" stroke-width="2"/><path d="M-46 10 L0 32 L46 10 L46 46 C46 60 26 72 0 72 C-26 72 -46 60 -46 46 Z" fill="#C9A464"/><line x1="70" y1="-2" x2="70" y2="42" stroke="#D4B483" stroke-width="3.5" stroke-linecap="round"/><circle cx="70" cy="50" r="6" fill="#D4B483"/><path d="M64 54 L70 68 L76 54" fill="none" stroke="#D4B483" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g></svg>"""

def header_home():
    logo = SMARTCLASS_LOGO_SVG.format(size=100)
    st.markdown(
        f'<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px">'
        f'{logo}'
        f"<h1 style='text-align:center; color:#F2EDE4'>SMART<br/>CLASS AI</h1>"
        f'</div>',
        unsafe_allow_html=True
    )


def header_dashboard():
    logo = SMARTCLASS_LOGO_SVG.format(size=85)
    st.markdown(
        f'<div style="display:flex; align-items:center; justify-content:center; gap:10px">'
        f'{logo}'
        f"<h2 style='text-align:left; color:#D4B483'>SMART<br/>CLASS AI</h2>"
        f'</div>',
        unsafe_allow_html=True
    )