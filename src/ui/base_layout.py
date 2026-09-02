import streamlit as st



def style_background_home():
    st.markdown("""
        <style>
            .stApp { background: radial-gradient(circle at 15% 8%, #283b41 0, #12181c 38%, #0d1113 100%) !important; }
            .hero-panel { padding: 2rem 0 1.5rem; max-width: 780px; }
            .eyebrow { color: #e1bd79; font: 600 .76rem 'Outfit', sans-serif; letter-spacing: .13em; text-transform: uppercase; }
            .hero-copy { color: #b9c4c6; font: 400 1.12rem/1.7 'Outfit', sans-serif; max-width: 620px; margin: .8rem 0 1.4rem; }
            .portal-card { background: rgba(28,36,40,.88); border: 1px solid rgba(212,180,131,.24); border-radius: 20px; padding: 1.7rem; min-height: 220px; box-shadow: 0 18px 45px rgba(0,0,0,.18); }
            .portal-icon { font-size: 2rem; margin-bottom: .7rem; }
            .portal-copy { color: #aeb9bc; font: 400 .96rem/1.55 'Outfit', sans-serif; min-height: 48px; }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp { background: #11181b!important; }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
    st.markdown("""
        <style>
        @import url("https://fonts.googleapis.com/css2?family=Germania+One&display=swap");
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;
                padding-bottom:3rem !important;
                max-width: 1180px !important;
            }

            h1 {
                font-family: 'Germania One', cursive !important;
                font-size: 3.6rem !important;
                line-height:1.08 !important;
                margin-bottom:.35rem !important;
                color: #EDEAE3 !important;
            }
                

            h2 {
                font-family: 'Outfit', sans-serif!important;
                font-size: 2rem !important;
                line-height:1.15 !important;
                margin-bottom:.4rem !important;
                color: #EDEAE3 !important;
            }
                
            h3, h4, p, label, [data-testid="stMarkdownContainer"] {
                font-family: 'Outfit', sans-serif!important;
                color: #EDEAE3 !important;
            }
                

            button{
                background-color: #C9A464 !important;
                color: #412402 !important;
                padding: 10px 18px !important;
                border-radius: 10px !important;
                border: 0 !important;
                font-family: 'Outfit', sans-serif !important;
                font-weight: 650 !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                background-color: #273338 !important;
                color: #e7e9e3 !important;
                border: 1px solid rgba(212,180,131,.30) !important;
                }

            button[kind="tertiary"]{
                background-color: transparent !important;
                color: #d9c08c !important;
                border: 1px solid rgba(212,180,131,.35) !important;
                }

            button:hover{
                transform :translateY(-1px)}

            [data-testid="stMetric"] { background: #1c2428; border: 1px solid rgba(212,180,131,.18); border-radius: 14px; padding: 1rem; }
            [data-testid="stMetricLabel"] { font-family: 'Outfit', sans-serif !important; color: #aeb9bc !important; }
            [data-testid="stMetricValue"] { font-family: 'Outfit', sans-serif !important; color: #f0dbab !important; }
            [data-testid="stDataFrame"] { border: 1px solid rgba(212,180,131,.18); border-radius: 12px; overflow: hidden; }
            .stTextInput input, .stSelectbox div[data-baseweb="select"] > div { border-radius: 10px !important; }
        </style>  

                """
            ,unsafe_allow_html=True)
