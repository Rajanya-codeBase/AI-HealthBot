import streamlit as st
import pandas as pd
import requests
import os
import re
import html

from datetime import date
from io import BytesIO
from PIL import Image

# ReportLab PDF imports
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# ============================================================
# 1. PAGE DESIGN AND STYLING
# ============================================================

def apply_custom_design():

    st.markdown("""
    <style>
    .stApp {
        background-color: #F1F7FA;
    }

    [data-testid="stSidebar"] {
        background-color: #E4F2ED;
        border-right: 1px solid #C9DED5;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    h1, h2, h3 {
        color: #245B4B;
    }

    [data-testid="stHeader"] {
        background-color: transparent;
    }

    div.stButton > button {
        background-color: #078B72;
        color: white;
        border: none;
        border-radius: 7px;
        font-weight: 600;
        min-height: 40px;
    }

    div.stButton > button:hover {
        background-color: #06735F;
        color: white;
        border: none;
    }

    div.stDownloadButton > button {
        background-color: #078B72;
        color: white;
        border-radius: 7px;
        border: none;
    }

    div.stDownloadButton > button:hover {
        background-color: #06735F;
        color: white;
    }

    [data-testid="stTabs"] button {
        color: #245B4B;
        font-weight: 500;
    }

    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #078B72;
    }

    [data-testid="stTextArea"] textarea,
    [data-testid="stTextInput"] input {
        border-radius: 7px;
    }

    [data-testid="stAlert"] {
        border-radius: 7px;
    }

    </style>
    """, unsafe_allow_html=True)


# ============================================================
# 2. PDF GENERATOR - REPORTLAB
# ============================================================

def get_pdf_font():

    regular_candidates = [
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibri.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    ]

    bold_candidates = [
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/calibrib.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    ]

    regular_path = next(
        (path for path in regular_candidates if os.path.exists(path)),
        None
    )

    bold_path = next(
        (path for path in bold_candidates if os.path.exists(path)),
        None
    )

    if regular_path:

        try:
            if "HealthBotRegular" not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(
                    TTFont("HealthBotRegular", regular_path)
                )

            if bold_path:
                if "HealthBotBold" not in pdfmetrics.getRegisteredFontNames():
                    pdfmetrics.registerFont(
                        TTFont("HealthBotBold", bold_path)
                    )
            else:
                if "HealthBotBold" not in pdfmetrics.getRegisteredFontNames():
                    pdfmetrics.registerFont(
                        TTFont("HealthBotBold", regular_path)
                    )

            return "HealthBotRegular", "HealthBotBold"

        except Exception:
            pass

    return "Helvetica", "Helvetica-Bold"


def create_pdf(title, content):

    buffer = BytesIO()

    regular_font, bold_font = get_pdf_font()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm,
        title=title,
        author="AI HealthBot"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "HealthBotTitle",
        parent=styles["Title"],
        fontName=bold_font,
        fontSize=19,
        leading=25,
        textColor=colors.HexColor("#245B4B"),
        alignment=TA_CENTER,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "HealthBotHeading",
        parent=styles["Heading2"],
        fontName=bold_font,
        fontSize=12,
        leading=17,
        textColor=colors.HexColor("#078B72"),
        spaceBefore=10,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        "HealthBotBody",
        parent=styles["BodyText"],
        fontName=regular_font,
        fontSize=9.5,
        leading=15,
        textColor=colors.HexColor("#333333"),
        spaceAfter=5
    )

    story = []

    story.append(Paragraph(html.escape(title), title_style))

    story.append(
        Paragraph(
            "AI HealthBot | Personalized Health and Wellness Report",
            ParagraphStyle(
                "Subtitle",
                parent=body_style,
                alignment=TA_CENTER,
                textColor=colors.HexColor("#777777"),
                fontSize=8
            )
        )
    )

    story.append(Spacer(1, 5))
    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#078B72")
        )
    )
    story.append(Spacer(1, 12))

    # Convert generated Markdown into PDF paragraphs.
    for raw_line in str(content).splitlines():

        line = raw_line.strip()

        if not line:
            story.append(Spacer(1, 5))
            continue

        if line.startswith("#"):

            heading = line.lstrip("#").strip()
            story.append(
                Paragraph(html.escape(heading), heading_style)
            )

        elif line.startswith(("- ", "* ", "• ")):

            item = line[2:].strip()
            safe_item = html.escape(item)

            safe_item = re.sub(
                r"\*\*(.*?)\*\*",
                r"<b>\1</b>",
                safe_item
            )

            story.append(
                Paragraph(
                    "&#8226;&nbsp;&nbsp;" + safe_item,
                    body_style
                )
            )

        else:

            safe_line = html.escape(line)

            safe_line = re.sub(
                r"\*\*(.*?)\*\*",
                r"<b>\1</b>",
                safe_line
            )

            safe_line = re.sub(
                r"\*(.*?)\*",
                r"<i>\1</i>",
                safe_line
            )

            safe_line = safe_line.replace("`", "")

            story.append(
                Paragraph(safe_line, body_style)
            )

    # Footer on every page.
    def add_footer(canvas, document):

        canvas.saveState()

        canvas.setFont(regular_font, 8)
        canvas.setFillColor(colors.HexColor("#777777"))

        canvas.drawString(
            20 * mm,
            12 * mm,
            "AI HealthBot - Educational guidance only"
        )

        canvas.drawRightString(
            A4[0] - 20 * mm,
            12 * mm,
            f"Page {document.page}"
        )

        canvas.restoreState()

    pdf.build(
        story,
        onFirstPage=add_footer,
        onLaterPages=add_footer
    )

    return buffer.getvalue()


def show_pdf_download(title, content, filename):

    try:

        pdf_data = create_pdf(title, content)

        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_data,
            file_name=filename,
            mime="application/pdf",
            key=f"pdf_{filename}"
        )

    except Exception as error:

        st.error(f"PDF generation failed: {error}")


# ============================================================
# 3. HEALTH PROFILE - SESSION ONLY
# ============================================================

def initialize_profile():

    defaults = {
        "healthGoal": "Improve general health",
        "medicalConditions": "None",
        "activityLevel": "15 Minutes Of Exercise Daily",
        "dietaryPreference": "Vegetarian",
        "dietaryRestrictions": "None"
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


def build_health_context():

    return f"""
USER HEALTH PROFILE

Health Goals:
{st.session_state.healthGoal}

Medical Conditions:
{st.session_state.medicalConditions}

Daily Fitness Routine:
{st.session_state.activityLevel}

Food Preferences:
{st.session_state.dietaryPreference}

Dietary Restrictions:
{st.session_state.dietaryRestrictions}
"""


def display_health_profile():

    st.markdown("### 👤 Your Health Profile")

    profile_items = [
        ("🎯 Health Goals", "healthGoal"),
        ("🩺 Medical Conditions", "medicalConditions"),
        ("🏃 Daily Routine", "activityLevel"),
        ("🥗 Food Preferences", "dietaryPreference"),
        ("🚫 Dietary Restrictions", "dietaryRestrictions")
    ]

    for label, key in profile_items:

        st.markdown(f"**{label}**")
        st.write(
            st.session_state.get(key) or "Not provided"
        )
        st.write("")


# ============================================================
# 4. SIDEBAR - ACCOUNT AND HEALTH PROFILE
# ============================================================

def render_sidebar(user_name, user_email):

    with st.sidebar:

        st.markdown("## 👤 My Account")

        st.write(f"**Name:** {user_name}")
        st.write("**Email:**")

        st.markdown(
            f'<a href="mailto:{html.escape(user_email)}">'
            f'{html.escape(user_email)}</a>',
            unsafe_allow_html=True
        )

        st.divider()

        if st.button(
            "Logout",
            use_container_width=True,
            key="logout_button"
        ):

            st.session_state.logout_requested = True
            st.rerun()

        st.divider()

        st.markdown("### Your Health Profile")

        with st.form("health_profile_form"):

            goals = st.text_area(
                "Health Goals",
                value=st.session_state.healthGoal,
                height=75
            )

            conditions = st.text_area(
                "Medical Conditions",
                value=st.session_state.medicalConditions,
                height=75
            )

            routine = st.text_area(
                "Fitness Routines",
                value=st.session_state.activityLevel,
                height=75
            )

            preferences = st.text_area(
                "Food Preferences",
                value=st.session_state.dietaryPreference,
                height=75
            )

            restrictions = st.text_area(
                "Dietary Restrictions",
                value=st.session_state.dietaryRestrictions,
                height=75
            )

            update = st.form_submit_button(
                "Update Profile",
                use_container_width=True
            )

            if update:

                st.session_state.healthGoal = goals.strip()
                st.session_state.medicalConditions = conditions.strip()
                st.session_state.activityLevel = routine.strip()
                st.session_state.dietaryPreference = preferences.strip()
                st.session_state.dietaryRestrictions = restrictions.strip()

                st.success("Health profile updated!")
                st.rerun()


# ============================================================
# 5. MEAL PLANNER
# ============================================================

def meal_planner(get_gemini_response):

    st.markdown("## 🍱 Personalized Meal Planner")

    st.write(
        "Generate a personalized Indian meal plan based on "
        "your health goals, food preferences, medical conditions "
        "and dietary restrictions."
    )

    display_health_profile()

    st.divider()

    plan_type = st.selectbox(
        "Choose your meal plan type",
        [
            "Complete 1-Day Meal Plan",
            "Complete 3-Day Meal Plan",
            "Complete 7-Day Meal Plan"
        ],
        key="meal_plan_type"
    )

    requirements = st.text_area(
        "Any additional requirements?",
        placeholder=(
            "Example: Include affordable Indian meals, "
            "simple recipes and easily available ingredients."
        ),
        key="meal_requirements"
    )

    if st.button(
        "🍱 Generate Meal Plan",
        use_container_width=True,
        key="generate_meal"
    ):

        prompt = f"""
You are a friendly Indian nutrition education assistant.

{build_health_context()}

Meal plan: {plan_type}
Additional requirements: {requirements}

Create a practical, medium-length Indian meal plan.

Instructions:
1. Include breakfast, lunch, evening snack and dinner.
2. Prefer Indian and Bengali foods such as dal, rice, roti,
   seasonal vegetables, poha, idli, upma, curd, chana,
   eggs, fish or chicken where suitable.
3. Respect food preferences, medical conditions and restrictions.
4. Give simple household portions such as one bowl, one cup
   or two rotis.
5. Explain the approximate nutritional benefits.
6. Include affordable ingredients and simple preparation tips.
7. Suggest reasonable substitutions where useful.
8. Do not claim that food cures diseases.
9. Avoid crash diets and extreme calorie restrictions.

Format:
- Short introduction
- Day-wise meal plan
- Portion suggestions
- Three practical Indian nutrition tips

Keep the response informative but medium length.
Use clear headings and easy English.
"""

        with st.spinner("Preparing your personalized meal plan..."):

            try:

                result = get_gemini_response(prompt)

                st.session_state.meal_result = result

            except Exception as error:

                st.error(f"Unable to generate meal plan: {error}")

    if st.session_state.get("meal_result"):

        st.divider()
        st.markdown("### Your Personalized Meal Plan")

        st.markdown(st.session_state.meal_result)

        show_pdf_download(
            "Personalized Meal Plan",
            st.session_state.meal_result,
            "Meal_Plan.pdf"
        )


# ============================================================
# 6. FOOD ANALYZER
# ============================================================

def food_analyzer(get_gemini_response, input_image_setup):

    st.markdown("## 📸 AI Food Analyzer")

    st.write(
        "Upload an image of your meal to receive an approximate "
        "food and nutrition analysis."
    )

    uploaded_file = st.file_uploader(
        "Upload Food Image",
        type=["jpg", "jpeg", "png"],
        key="food_image_upload"
    )

    if uploaded_file:

        try:

            image = Image.open(uploaded_file)

            st.image(
                image,
                caption="Your Uploaded Food",
                width=350
            )

        except Exception:

            st.error("Unable to open this image.")
            return

        if st.button(
            "🔍 Analyze Food",
            use_container_width=True,
            key="analyze_food"
        ):

            prompt = f"""
You are an Indian food and nutrition education assistant.

Analyze the uploaded food photograph.

{build_health_context()}

Explain:

1. Identify the visible food items and likely ingredients.
2. Estimate the portion using Indian household measurements.
3. Estimate calories, protein, carbohydrates and fat.
4. Mention two nutritional benefits.
5. Identify possible dietary concerns or restrictions.
6. Suggest one practical improvement if needed.

Consider Indian and Bengali food preparations where relevant.

Do not invent ingredients that cannot be identified.
Clearly state that image-based nutrition values are estimates.
Do not diagnose medical conditions.

Keep the answer medium length and easy to understand.
"""

            with st.spinner("Analyzing your food..."):

                try:

                    image_data = input_image_setup(uploaded_file)

                    result = get_gemini_response(
                        prompt,
                        image_data
                    )

                    st.session_state.food_result = result

                except Exception as error:

                    st.error(f"Food analysis failed: {error}")

    if st.session_state.get("food_result"):

        st.divider()
        st.markdown("### Your Food Nutrition Analysis")

        st.markdown(st.session_state.food_result)

        show_pdf_download(
            "Food Nutrition Analysis",
            st.session_state.food_result,
            "Food_Analysis.pdf"
        )


# ============================================================
# 7. HEALTH INSIGHTS
# ============================================================

def health_insights(get_gemini_response):

    st.markdown("## ❤️ Personalized Health Insights")

    st.write(
        "Ask questions about nutrition, healthy eating "
        "and everyday wellness."
    )

    question = st.text_area(
        "Ask your health and nutrition question",
        placeholder=(
            "Example: How can I improve my daily eating habits "
            "with affordable Indian foods?"
        ),
        key="health_question"
    )

    if st.button(
        "💡 Generate Health Insights",
        use_container_width=True,
        key="generate_insights"
    ):

        if not question.strip():

            st.warning("Please enter your question.")

        else:

            prompt = f"""
You are a friendly health and nutrition education assistant.

{build_health_context()}

User question:
{question}

Provide a medium-length answer containing:

1. A clear explanation of the topic.
2. Three practical suggestions.
3. Relevant Indian food or lifestyle examples.
4. One important precaution.

Use affordable and familiar Indian foods where relevant,
such as dal, vegetables, fruits, curd, rice and roti.

Keep the answer practical, clear and easy to understand.

Do not diagnose diseases or prescribe medicines.
Do not suggest stopping prescribed treatment.
Recommend qualified medical advice when appropriate.
"""

            with st.spinner("Preparing your health insights..."):

                try:

                    result = get_gemini_response(prompt)

                    st.session_state.insights_result = result

                except Exception as error:

                    st.error(f"Unable to generate insights: {error}")

    if st.session_state.get("insights_result"):

        st.divider()
        st.markdown("### Your Health Insights")

        st.markdown(st.session_state.insights_result)

        show_pdf_download(
            "Personalized Health Insights",
            st.session_state.insights_result,
            "Health_Insights.pdf"
        )


# ============================================================
# 8. WORKOUT PLANNER
# ============================================================

def workout_planner(get_gemini_response):

    st.markdown("## 🏃 Personalized Workout Planner")

    st.write(
        "Create a realistic exercise plan based on your "
        "fitness routine and available time."
    )

    level = st.selectbox(
        "Fitness Level",
        ["Beginner", "Intermediate", "Advanced"],
        key="workout_level"
    )

    duration = st.selectbox(
        "Plan Duration",
        ["1 Day", "3 Days", "7 Days"],
        key="workout_duration"
    )

    available_time = st.selectbox(
        "Available Time",
        ["15 Minutes", "30 Minutes", "45 Minutes", "60 Minutes"],
        key="workout_time"
    )

    location = st.selectbox(
        "Workout Location",
        ["Home", "Gym", "Outdoor"],
        key="workout_location"
    )

    if st.button(
        "🏋️ Generate Workout Plan",
        use_container_width=True,
        key="generate_workout"
    ):

        prompt = f"""
You are a practical Indian fitness and wellness assistant.

{build_health_context()}

Fitness level: {level}
Plan duration: {duration}
Available time: {available_time}
Location: {location}

Create a medium-length and realistic workout plan.

Include:
1. Short warm-up.
2. Main exercises with sets or duration.
3. Rest periods.
4. Cool-down stretches.
5. A simple weekly schedule.
6. Two practical daily activity tips.

Consider the user's medical conditions and limitations.
Use accessible exercises suitable for the selected location.
Avoid excessive exercise and unrealistic body goals.
Never recommend exercising through pain.

Recommend professional advice before starting exercise
if the user has relevant medical conditions.

Use simple English and clear headings.
"""

        with st.spinner("Preparing your workout plan..."):

            try:

                result = get_gemini_response(prompt)

                st.session_state.workout_result = result

            except Exception as error:

                st.error(f"Unable to generate workout plan: {error}")

    if st.session_state.get("workout_result"):

        st.divider()
        st.markdown("### Your Personalized Workout Plan")

        st.markdown(st.session_state.workout_result)

        show_pdf_download(
            "Personalized Workout Plan",
            st.session_state.workout_result,
            "Workout_Plan.pdf"
        )


# ============================================================
# 9. PROGRESS TRACKER - ONLY BACKEND SAVED FEATURE
# ============================================================

def progress_tracker(backend_session):

    st.markdown("## 📊 Progress Tracker")

    st.write(
        "Record your daily water intake, physical activity, "
        "sleep and mood. Your records are saved in the backend "
        "for your authenticated account."
    )

    st.markdown("### 📝 Record Today's Wellness")

    with st.form("progress_form"):

        water = st.number_input(
            "Water Intake (litres)",
            min_value=0.0,
            max_value=15.0,
            value=2.0,
            step=0.25
        )

        activity = st.number_input(
            "Physical Activity (minutes)",
            min_value=0,
            max_value=600,
            value=30
        )

        sleep = st.number_input(
            "Sleep Duration (hours)",
            min_value=0.0,
            max_value=24.0,
            value=8.0,
            step=0.5
        )

        mood = st.selectbox(
            "Today's Mood",
            [
                "Excellent",
                "Good",
                "Okay",
                "Tired",
                "Stressed",
                "Prefer not to say"
            ]
        )

        submitted = st.form_submit_button(
            "💾 Save Today's Progress",
            use_container_width=True
        )

    if submitted:

        payload = {
            "recordDate": str(date.today()),
            "waterIntake": water,
            "activityMinutes": activity,
            "sleepHours": sleep,
            "mood": mood
        }

        try:

            response = backend_session.post(
                "https://ai-healthbot-mxs3.onrender.com/api/progress/save",
                json=payload,
                timeout=15
            )

            if response.status_code in (200, 201):

                st.success("Your progress has been saved successfully!")

                st.rerun()

            else:

                st.error(
                    f"Could not save progress: {response.text}"
                )

        except requests.RequestException as error:

            st.error(
                f"Backend connection failed: {error}"
            )

    st.divider()

    st.markdown("### 📅 Your Progress History")

    if st.button(
        "🔄 Refresh Progress History",
        key="refresh_progress"
    ):
        st.rerun()

    try:

        response = backend_session.get(
            "https://ai-healthbot-mxs3.onrender.com/api/progress/my-records",
            timeout=15
        )

        if response.status_code == 200:

            records = response.json()

            if isinstance(records, dict):
                records = records.get("records", records.get("data", []))

            if records:

                df = pd.DataFrame(records)

                rename_columns = {
                    "recordDate": "Date",
                    "waterIntake": "Water (L)",
                    "activityMinutes": "Activity (Minutes)",
                    "sleepHours": "Sleep (Hours)",
                    "mood": "Mood"
                }

                df = df.rename(columns=rename_columns)

                display_columns = [
                    column for column in [
                        "Date",
                        "Water (L)",
                        "Activity (Minutes)",
                        "Sleep (Hours)",
                        "Mood"
                    ]
                    if column in df.columns
                ]

                if display_columns:

                    st.dataframe(
                        df[display_columns],
                        use_container_width=True,
                        hide_index=True
                    )

                    csv_data = df[display_columns].to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        "📥 Download Progress Report",
                        data=csv_data,
                        file_name="AI_HealthBot_Progress.csv",
                        mime="text/csv"
                    )

                else:

                    st.warning(
                        "The backend returned records in an unexpected format."
                    )

            else:

                st.info(
                    "No progress records found. Save your first daily record!"
                )

        elif response.status_code == 401:

            st.error(
                "Your backend session has expired. Please log in again."
            )

        else:

            st.error(
                f"Unable to retrieve progress: {response.text}"
            )

    except requests.RequestException as error:

        st.error(
            f"Spring Boot backend connection failed: {error}"
        )


# ============================================================
# 10. MAIN DASHBOARD
# ============================================================

def render_tab_features(
    user_name,
    user_email,
    backend_session,
    get_gemini_response,
    input_image_setup
):

    initialize_profile()

    apply_custom_design()

    render_sidebar(
        user_name,
        user_email
    )

    st.markdown(
        """
        <h1 style="color:#245B4B; margin-bottom:5px;">
            🤖 AI HealthBot
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"Welcome, {html.escape(str(user_name))}! 👋"
    )

    st.warning(
        "⚠️ This app provides AI-generated guidance "
        "and is not a substitute for professional medical advice."
    )

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🍱 Meal Planner",
        "🥗 Food Analyzer",
        "💗 Health Insights",
        "🏃 Workout Planner",
        "📊 Progress Tracker"
    ])

    with tab1:

        meal_planner(
            get_gemini_response
        )

    with tab2:

        food_analyzer(
            get_gemini_response,
            input_image_setup
        )

    with tab3:

        health_insights(
            get_gemini_response
        )

    with tab4:

        workout_planner(
            get_gemini_response
        )

    with tab5:

        progress_tracker(
            backend_session
        )