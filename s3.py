import streamlit as st

# Set config first
st.set_page_config(page_title="My App", layout="centered")

# Sidebar Navigation
st.sidebar.title("Pages")
page = st.sidebar.radio('Go to', ['home', 'about', 'contact', 'support'])

# Home Page
if page == "home":
    st.title("Home Page 🌍")
    st.subheader("This is for the Home page")
    st.markdown("We create **Interactive Home pages** 👌❤️")

# About Page
elif page == "about":
    st.title("About Page 😎🥱")
    st.text("Here the content is about the page")

# Contact Page
elif page == "contact":
    st.title("Contact Page 🤝")
    with st.form("contact_form"):
        name = st.text_input("Enter your name")
        email = st.text_input("Enter your email")
        message = st.text_area("Send us a message")
        submit = st.form_submit_button("Send")
        if submit:
            st.success(f"Thank you {name}! We'll get back to you soon.")

# Support Page
elif page == "support":
    st.title("Support Page 💪")
    st.text("Please support our pages 😊")

st.balloons()

st.snow()

































# import streamlit as st

# st.sidebar.title("pages")
# page=st.set_page_config((page_title="page",layout='centered'))
# page=st.sidebar.radio('Go to',['home','about','contact','support'])

# if page=="home":
#     st.title("Home page 🌍")
#     st.subheader("This is for home page")
#     st.markdown("""We create Interactive Home pages 👌❤️""")
# elif page=="about":
#     st.title("This is for About page 😎🥱")
#     st.text("Here the content is about the page")
# elif page=="contact":
#     with st.form("contact"):
#         st.title("Contact page 🤝")
#         name=st.text_input("enter the user name")
#         email=st.text_input("enter the emain")
#         st.text_area("please send a message")
#         submit=st.form_submit_button("send")
#         if submit:
#             st.success(f"Thank you(name)")
# elif page=="support":
#     st.title("Support page 💪")
#     st.text("Please do Support our pages 😊")
# st.balloons()