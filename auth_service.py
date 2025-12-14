import requests
from firebase_admin import auth
from firebase_config import db

API_KEY = "AIzaSyB6WFNG5x7aeL0_X6MCXBzXv-CIYDZ5bF0"

def signup_user(name, email, password):
    try:
        user = auth.create_user(
            email=email,
            password=password
        )

        db.collection("users").document(user.uid).set({
            "name": name,
            "email": email,
            "role": "user"
        })

        return True, "Signup successful"
    except Exception as e:
        return False, str(e)


def login_user(email, password):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}"

    payload = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }

    response = requests.post(url, json=payload)
    data = response.json()

    if "idToken" in data:
        user = auth.get_user_by_email(email)
        return True, user.uid
    else:
        return False, data["error"]["message"]
