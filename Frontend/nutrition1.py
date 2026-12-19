import os
import re
import streamlit as st
import requests

from dotenv import load_dotenv
from google import genai
from google.genai import types

from TabFeatures import render_tab_features


# ============================================================
# 1. ENVIRONMENT CONFIGURATION
# ============================================================

load_dotenv()

API_BASE_URL = os.getenv(
    "SPRING_BOOT_API_URL",
    "https://ai-healthbot-mxs3.onrender.com"
).rstrip("/")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

MODEL_NAME = "gemini-3.8-flash"


# ============================================================
# 2. STREAMLIT PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI HealthBot",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 3. GEMINI INITIALIZATION
# ============================================================

client = None

if GOOGLE_API_KEY:
    try:
        client = genai.Client(
            api_key=GOOGLE_API_KEY
        )
    except Exception as error:
        st.error(f"Gemini initialization failed: {error}")
else:
    st.warning(
        "Google API key is missing. Add GOOGLE_API_KEY to your .env file."
    )


def get_gemini_response(prompt, image_data=None):

    if client is None:
        raise ValueError(
            "Gemini is not configured. Check your Google API key."
        )

    contents = [prompt]

    if image_data:
        contents.extend(image_data)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            max_output_tokens=1800,
            temperature=0.5
        )
    )

    if not response.text:
        raise ValueError(
            "Gemini returned an empty response. Please try again."
        )

    return response.text


# ============================================================
# 4. IMAGE PROCESSING
# ============================================================

def input_image_setup(uploaded_file):

    if uploaded_file is None:
        return None

    return [
        types.Part.from_bytes(
            data=uploaded_file.getvalue(),
            mime_type=uploaded_file.type
        )
    ]


# ============================================================
# 5. SESSION INITIALIZATION
# ============================================================

def initialize_session():

    defaults = {
        "logged_in": False,
        "user_name": "",
        "user_email": "",
        "auth_mode": "Login",
        "backend_session": requests.Session(),
        "logout_requested": False
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


initialize_session()


# ============================================================
# 6. BACKEND ERROR HANDLING
# ============================================================

def get_error_message(response):

    try:

        data = response.json()

        if isinstance(data, dict):

            return (
                data.get("message")
                or data.get("error")
                or str(data)
            )

        return str(data)

    except ValueError:

        return response.text or "Unknown backend error."


# ============================================================
# 7. REGISTRATION PAGE
# ============================================================

def registration_page():

    st.title("Create Your AI HealthBot Account")

    st.write(
        "Create your account to access your personalized "
        "AI healthBot."
    )

    with st.form("register_form"):

        name = st.text_input(
            "Full Name",
            placeholder="Enter your full name"
        )

        email = st.text_input(
            "Email Address",
            placeholder="Enter your email"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

    if submitted:

        name = name.strip()
        email = email.strip().lower()

        if not name:

            st.error("Please enter your name.")

        elif not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email
        ):

            st.error("Please enter a valid email address.")

        elif len(password) < 8:

            st.error(
                "Password must contain at least 8 characters."
            )

        elif password != confirm_password:

            st.error("Passwords do not match.")

        else:

            try:

                response = requests.post(
                    f"{API_BASE_URL}/api/auth/register",
                    json={
                        "name": name,
                        "email": email,
                        "password": password
                    },
                    timeout=15
                )

                if response.status_code in (200, 201):

                    st.success(
                        "Registration successful! Please log in."
                    )

                    st.session_state.auth_mode = "Login"
                    st.rerun()

                else:

                    st.error(get_error_message(response))

            except requests.RequestException as error:

                st.error(
                    f"Spring Boot connection failed: {error}"
                )


# ============================================================
# 8. LOGIN PAGE
# ============================================================

def login_page():

    st.title("Welcome Back to AI HealthBot")

    st.write(
        "Log in to access your personalized health dashboard."
    )

    with st.form("login_form"):

        email = st.text_input(
            "Email Address",
            placeholder="Enter your registered email"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if submitted:

        email = email.strip().lower()

        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email
        ):

            st.error("Please enter a valid email address.")

        elif not password:

            st.error("Please enter your password.")

        else:

            new_session = requests.Session()

            try:

                response = new_session.post(
                    f"{API_BASE_URL}/api/auth/login",
                    json={
                        "email": email,
                        "password": password
                    },
                    timeout=15
                )

                if response.status_code == 200:

                    result = response.json()

                    old_session = st.session_state.backend_session
                    old_session.close()

                    st.session_state.backend_session = new_session

                    st.session_state.logged_in = True

                    st.session_state.user_email = (
                        result.get("email") or email
                    )

                    st.session_state.user_name = (
                        result.get("name")
                        or email.split("@")[0]
                    )

                    # Clear previous user's temporary data.
                    keys_to_clear = [
                        "healthGoal",
                        "medicalConditions",
                        "activityLevel",
                        "dietaryPreference",
                        "dietaryRestrictions",
                        "meal_result",
                        "food_result",
                        "insights_result",
                        "workout_result",
                        "health_profile"
                    ]

                    for key in keys_to_clear:
                        st.session_state.pop(key, None)

                    st.session_state.logout_requested = False

                    st.success("Login successful!")

                    st.rerun()

                else:

                    new_session.close()

                    st.error(get_error_message(response))

            except requests.RequestException as error:

                new_session.close()

                st.error(
                    f"Backend connection failed: {error}"
                )


# ============================================================
# 9. AUTHENTICATION PAGE
# ============================================================

def authentication_page():

    st.title("AI HealthBot")

    st.write(
        "Your personal AI-powered assistant for nutrition, "
        "food analysis, fitness and wellness."
    )

    st.divider()

    auth_choice = st.radio(
        "Choose an option",
        ["Login", "Register"],
        horizontal=True,
        key="auth_mode"
    )

    if auth_choice == "Login":

        login_page()

    else:

        registration_page()


# ============================================================
# 10. LOGOUT
# ============================================================

def logout():

    backend_session = st.session_state.get(
        "backend_session"
    )

    if backend_session:

        try:

            backend_session.post(
                f"{API_BASE_URL}/api/auth/logout",
                timeout=10
            )

        except requests.RequestException:
            pass

        backend_session.close()

    st.session_state.clear()

    st.session_state.logged_in = False
    st.session_state.user_name = ""
    st.session_state.user_email = ""
    st.session_state.auth_mode = "Login"
    st.session_state.backend_session = requests.Session()
    st.session_state.logout_requested = False

    st.rerun()


# ============================================================
# 11. DASHBOARD
# ============================================================

def dashboard():

    if st.session_state.get("logout_requested"):

        logout()

    render_tab_features(
        user_name=st.session_state.user_name,
        user_email=st.session_state.user_email,
        backend_session=st.session_state.backend_session,
        get_gemini_response=get_gemini_response,
        input_image_setup=input_image_setup
    )


# ============================================================
# 12. APPLICATION ENTRY POINT
# ============================================================

if st.session_state.logged_in:

    dashboard()

else:

    authentication_page()