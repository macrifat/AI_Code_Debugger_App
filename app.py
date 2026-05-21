import streamlit as st
from PIL import Image
from api_working import generate_images


st.title('Error finding in Code', anchor=False)
st.subheader('Dont upload more than 3 images', anchor=False)

st.divider()

with st.sidebar:
    st.title('Upload your images here')
    
    images=st.file_uploader(
        "Upload Images",
        type=['JPG','JPEG','PNG'],
        accept_multiple_files= True
        )
    
    pil_img=[]
    for img in images:
        conv_img=Image.open(img)
        pil_img.append(conv_img)
        
    if images:
        col = st.columns(len(images))
        if len(images)> 3:
            st.warning("Please select max 3 images")
        else:
            st.write("Images uploded")
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)
    
    
    selected=st.selectbox("Select your options",
                 
                 ('Hints','solutions with code'),
                 index=None)
    
    if selected == 'Hints':
        pressed= st.button("Hints", type='primary')
    elif selected== None:
        pressed= None
    else:
        pressed= st.button("Debug Code", type='primary')
        
    if pressed:
        if images is None:
            st.warning("select At least one images ")
            
st.write('hello')           

if selected and pressed:
    with st.container(border=True):
        st.subheader("Your results")
        st.write("You images uploade and result will be shown here")
    
        with st.spinner("AI is working, please wait......"):
            if selected=='Hints':
                prompt='Give the hints from this photo'
                gen_note=generate_images(pil_img,prompt)
            if selected =='solutions with code':
                prompt='Debugg the code from screen shots and show the correct code'
                gen_note=generate_images(pil_img,prompt)
            st.markdown(gen_note)