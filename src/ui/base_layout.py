import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #12181C!important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#1C2428!important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #1C2428!important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
# asdasd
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
            }

            h1 {
                font-family: 'Germania One', cursive !important;
                font-size: 3.6rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
                color: #EDEAE3 !important;
            }
                

            h2 {
                font-family: 'Germania One', cursive!important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
                color: #EDEAE3 !important;
            }
                
            h3, h4, p {
                font-family: 'Germania One', cursive!important;    
                color: #EDEAE3 !important;
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #C9A464 !important;
                color: #412402 !important;
                padding: 10px 20px !important;
                border-radius: 8px !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #C9A464 !important;
                color: #412402 !important;
                padding: 10px 20px !important;
                border-radius: 8px !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: #C9A464 !important;
                color: #412402 !important;
                padding: 10px 20px !important;
                border-radius: 8px !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}
        </style>  

                """
            ,unsafe_allow_html=True)