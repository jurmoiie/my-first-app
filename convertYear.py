import streamlit as st
st.title("แอปพลิเคชั่นเปลี่ยนแปลงปี พ.ศ. เป็น ค.ศ.")

buddhist = int(input("กรอกปี พ.ศ.: "))

christian = buddhist - 543

print("ปี ค.ศ. คือ", christian)
