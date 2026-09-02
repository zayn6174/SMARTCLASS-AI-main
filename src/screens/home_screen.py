import streamlit as st
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home
def home_screen():


    style_background_home()
    style_base_layout()


    st.markdown("""
        <div class="hero-panel">
          <div class="eyebrow">Attendance, made effortless</div>
          <h1>SMARTCLASS AI</h1>
          <p class="hero-copy">A faster, review-first way for classrooms to record attendance using face or voice recognition.</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("""
            <div class="portal-card">
              <div class="portal-icon">🎒</div>
              <h2>Student portal</h2>
              <p class="portal-copy">Sign in with FaceID, join classes by QR code, and track your attendance in one place.</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button('Student Portal', type='primary', icon=':material/arrow_outward:', icon_position='right'):
            st.session_state['login_type']='student'
            st.rerun()

    with col2:
        st.markdown("""
            <div class="portal-card">
              <div class="portal-icon">🧑‍🏫</div>
              <h2>Teacher portal</h2>
              <p class="portal-copy">Create courses, capture a classroom, and approve attendance before it is saved.</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button('Teacher Portal', type='primary', icon=':material/arrow_outward:', icon_position='right'):
            st.session_state['login_type']='teacher'
            st.rerun()

    footer_home()
