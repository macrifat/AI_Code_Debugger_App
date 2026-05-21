from google import genai
import os
from dotenv import load_dotenv
import streamlit as st

from PIL import Image


load_dotenv()

gem_api_key= os.getenv("GEMINI_API_KEY")

client= genai.Client(api_key=gem_api_key)
'''
#uploading images
images= st.file_uploader(
    "Image uploaded",
    type=["jpg","jpeg","png"],
    accept_multiple_files=True
)


pil_img=[]

for img in images:
    con_img=Image.open(img)
    pil_img.append(con_img)


'''


        
def generate_images(images, prompt):

    #prompt="Summarize the picture and me about these picture"
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt]
        )
    return response.text

#st.markdown(response.text)