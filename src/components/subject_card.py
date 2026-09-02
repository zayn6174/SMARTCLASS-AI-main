import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:linear-gradient(135deg,#202b2f,#172023); border-left:4px solid #C9A464; padding:22px; border-radius:16px; border:1px solid rgba(201,164,100,.22); margin-bottom:10px; box-shadow:0 12px 30px rgba(0,0,0,.12);">
        <h3 style="margin:0; color:#F2EDE4; font-size:1.3rem; font-family:Outfit,sans-serif">{name}</h3>
        <p style="color:#B7B2A8; margin:9px 0 14px; font-family:Outfit,sans-serif">Code <span style="background:#3A2F1E; color:#D4B483; padding:3px 8px; border-radius:6px;">{code}</span> &nbsp;·&nbsp; Section {section}</p>
        
        """
    
    if stats:
        html+= """
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
        """
        for icon, label, value in stats:
            html+= f'<div style="background: #C9A46420; color:#D4B483; padding:5px 12px; border-radius:12px; font-size:0.9rem">{icon} <b>{value}</b> {label} </div>'
        
        html+= "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
