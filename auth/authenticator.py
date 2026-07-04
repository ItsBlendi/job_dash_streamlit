import streamlit as st
from database.db_manager import DatabaseManager
from models.user import User
from utils.exceptions import AuthError


class Authenticator:
    """
    Handles user registration and login.
    Demonstrates:
    - OOP
    - Authentication
    - Authorization
    """

    def __init__(self, database: DatabaseManager):
        self.database = database

    def register(self, username: str, password: str):

        if self.database.get_user(username):
            raise AuthError("Username already exists.")

        password_hash = User.hash_password(password)

        self.database.create_user(
            username,
            password_hash,
            "user"
        )

        return True

    def login(self, username: str, password: str):

        user = self.database.get_user(username)

        if not user:
            raise AuthError("User does not exist.")

        if not User.verify_password(password, user["password_hash"]):
            raise AuthError("Incorrect password.")

        st.session_state["user"] = {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"]
        }

        return True

    def logout(self):

        if "user" in st.session_state:
            del st.session_state["user"]

    def is_logged_in(self):

        return "user" in st.session_state