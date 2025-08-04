# import streamlit as st
# import pandas as pd


from streamlit_lottie import st_lottie
import requests

def home(url):
    r=requests.get(url)
    if r.status_code!=200:
        return None
    return r.json()

s=home("https://assets2.lottiefiles.com/packages/lf20_qp1q7mct.json")
st_lottie(s,height=300)



# checkbox
# st.checkbox('hello')
# st.radio("gender",['Male','Female'])
# st.multiselect("sekect",[1,2,3])

# a=st.text_input("enter ur name")
# st.number_input('enter ur age',min_value=0,max_value=60)
# if st.button("Click me"):
#     st.success(f"Thank you{a}")

# mapping locations
# data=pd.DataFrame({
#     'longitude':[78.4772],
#     'latitude':[17.4065]
# })
# st.map(data=data,zoom=12)

# st.metric("Revenue","$100",+5)      # increasing  growth

# st.file_uploader('file')           #  uploading a file

# st.camera_input('selfie please')    #  camera

# st.download_button("down","streamlit",file_name='a.txt')       # downloads file


# if st.button('click here'):
#     st.error("button not works")                 #  errors

# if st.button('done'):
#     st.success("button works fine")              # button works


## DataFrame
# df=pd.DataFrame({
#     "name":["a","b","c","d"],
#     "scores":[67,78,90,89]
# })
# st.dataframe(df)
# st.table(df.head(1))

## charts 
# st.line_chart(df)
# st.area_chart(df)
# st.bar_chart(df)
# st.scatter_chart(df)


## scrolls
# import time
# progress=st.progress(0)
# for i in range(100):
#   time.sleep(0.95)
#   progress.progress(i+1)


## loading
# with st.spinner("loading......."):
#     time.sleep(3)
# st.title("hello title")
# st.header("hello")
# st.subheader('hello')
# st.text("vinni")
# st.markdown("**Chinni**")
# st.code("HWru")
# st.button("click")
# st.balloons()
# st.snow()