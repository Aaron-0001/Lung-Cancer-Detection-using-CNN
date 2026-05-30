#Importing the necessary libraries
import pickle
import streamlit as st
from tensorflow.keras.utils import img_to_array,load_img
import numpy as np

#Loading the model
with open('model.pkl','rb') as f:
  model=pickle.load(f)

#Prediction and generating the patient report
def predictf(img):
  ch=0
  test_image=load_img(img,target_size=(64,64))
  test_image=img_to_array(test_image)
  test_image=np.expand_dims(test_image,axis=0)/255.0
  pred=model.predict(test_image)

  print(pred[0][0])
  if(pred[0][0]>=0.5):
    st.write("**Prediction: Adenocarcinoma**")
    ch=1
  elif(pred[0][0]>=0.1):
    st.write("**Prediction: Squamouscell Carcinoma**")
    ch=2
  elif(pred[0][0]<0.1 and pred[0][0]>=0.01):
    st.write("**Prediction: Large Cell Carcinoma**")
    ch=3
  else:
    st.write("**Prediction: Normal**")

  if(ch==1):
    st.write("\n**Patient Report:**\t")
    st.write("Adenocarcinoma is a type of cancer. It starts in the glands that line your organs.\nAdenocarcinoma cancers can affect several areas of your body, including your lungs,\nstomach, pancreas and colon. Treatment options include surgery, chemotherapy or radiation therapy.\nSurvival rates vary depending on the location, stage and type of adenocarcinoma.")
  elif(ch==2):
    st.write("\n**Patient Report:**\t")
    st.write("Squamous cell carcinoma is a type of skin cancer caused by an overproduction of squamous cells in your epidermis,\nthe top layer of your skin. Exposing your skin to the sun’s UV rays puts you at a high risk of getting skin cancer.\nTreatment to remove cancer leads to a positive prognosis if the cancer is found and treated early.")
  elif(ch==3):
    st.write("\n**Patient Report:**\t")
    st.write("This type of lung cancer is named so because of its large, abnormal-looking cells.\nThese cells can be found throughout the lungs. They also tend to grow more quickly\nand spread faster than other forms of non-small cell lung cancers. ")
  else:
    st.write("\n**Patient Report:**\t")
    st.write("You are fine (probably)")


#Streamlit webpage
st.title('Lung Cancer Detection')

#uploading the image
uploaded=st.file_uploader('Upload a CT scan image',type=['jpg','jpeg','png'])


if uploaded is not None:
    img=uploaded.read()


    with open('temp.jpg','wb') as f:
        f.write(img)

    img='temp.jpg'

    st.image(img,caption='Uploaded Image')

    predictf(img)

