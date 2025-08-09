import streamlit as st
import requests

st.title("Movie review app")
review=st.text_area("enter your review here", key="review")
button=st.button("submit", key="submit")
if button:
    data={"review":review}
    response=requests.post("http://127.0.0.1:5000/",json=data)
    response=response.json()
    st.write(response["review"],response["score"])
    print(response)
# pos=st.button("highest")4eD
# neg=st.button("lowest")
col1,cls2=st.columns(2)
with col1:
    click=st.button("higest")
    if click:
        response=requests.get("http://127.0.0.1:5000/positive")
        data=response.json()
        # result=data["review"]
        result=data["data"]
        for i in result:
            st.text(i)
        
        
with cls2:
    click=st.button("lowest")
    if click:
        response=requests.get("http://127.0.0.1:5000/negative")
        data=response.json()
        result=data["data"]
        for i in result:
            st.text(i)
        
