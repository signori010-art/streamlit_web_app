import streamlit as st
from PIL import Image

#　テキスト
st.title('サプーアプリ')
st.caption('これはサプーの動画用のテストアプリです')

#　画像
image = Image.open('./data/スクリーンショット 2025-12-21 182808.png')
st.image(image, width=200)

print("supu")