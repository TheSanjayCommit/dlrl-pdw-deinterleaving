# # import firebase_admin
# # from firebase_admin import credentials, firestore, auth

# # cred = credentials.Certificate("serviceAccountKey.json")

# # if not firebase_admin._apps:
# #     firebase_admin.initialize_app(cred)

# # db = firestore.client()



# #for development purpose
# import json
# import streamlit as st
# import firebase_admin
# from firebase_admin import credentials, firestore, auth

# firebase_key = json.loads(st.secrets["firebase_key"])

# cred = credentials.Certificate(firebase_key)

# if not firebase_admin._apps:
#     firebase_admin.initialize_app(cred)

# db = firestore.client()




import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore

# Load Firebase credentials directly from Streamlit secrets (NO JSON)
cred = credentials.Certificate(dict(st.secrets["firebase_key"]))

if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

db = firestore.client()
