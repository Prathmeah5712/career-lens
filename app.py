import os
import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CareerLens | Student Career Analyzer",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp, input, textarea, button {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}

/* ---------- Background ---------- */
.stApp {
    background:
        radial-gradient(circle at 0% 0%, rgba(99,102,241,0.22) 0%, transparent 40%),
        radial-gradient(circle at 100% 0%, rgba(34,211,238,0.14) 0%, transparent 35%),
        radial-gradient(circle at 50% 100%, rgba(236,72,153,0.10) 0%, transparent 45%),
        #070b18;
    background-attachment: fixed;
}

.block-container {
    max-width: 1200px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

#MainMenu, footer, header { visibility: hidden; }

/* ---------- Text colours ---------- */
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] td {
    color: #cbd5e1;
    line-height: 1.75;
}
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    color: #f8fafc !important;
    font-weight: 700 !important;
    letter-spacing: -0.4px;
}
.stApp h3 { color: #a5b4fc !important; }
.stApp [data-testid="stMarkdownContainer"] strong { color: #67e8f9; }
.stApp [data-testid="stMarkdownContainer"] a { color: #818cf8; }
.stApp [data-testid="stMarkdownContainer"] code {
    background: rgba(129, 140, 248, 0.15);
    color: #c4b5fd;
    border-radius: 6px;
    padding: 2px 6px;
}
.stApp [data-testid="stMarkdownContainer"] li::marker { color: #22d3ee; }

/* ---------- Tables (roadmap fix) ---------- */
.stApp [data-testid="stMarkdownContainer"] table {
    display: block;
    overflow-x: auto;
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    border: 1px solid #1e293b;
    border-radius: 14px;
    margin: 16px 0;
}
.stApp [data-testid="stMarkdownContainer"] th {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    color: #ffffff !important;
    font-weight: 700;
    font-size: 13.5px;
    text-align: left;
    padding: 14px 16px;
    border: none;
    white-space: nowrap;
}
.stApp [data-testid="stMarkdownContainer"] td {
    padding: 14px 16px;
    font-size: 13.5px;
    vertical-align: top;
    border: none;
    border-top: 1px solid #1e293b;
    min-width: 160px;
}
.stApp [data-testid="stMarkdownContainer"] tr:nth-child(even) td {
    background: rgba(30, 41, 59, 0.45);
}
.stApp [data-testid="stMarkdownContainer"] tr:hover td {
    background: rgba(99, 102, 241, 0.10);
}
.stApp [data-testid="stMarkdownContainer"] td:first-child {
    color: #22d3ee;
    font-weight: 700;
    min-width: 70px;
}

/* ---------- Hero ---------- */
.hero {
    background: linear-gradient(145deg, rgba(17,24,39,0.85), rgba(15,23,42,0.65));
    border: 1px solid rgba(129, 140, 248, 0.25);
    border-radius: 22px;
    padding: 40px 44px;
    margin-bottom: 36px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255,255,255,0.04);
    backdrop-filter: blur(10px);
}
.brand-badge {
    display: inline-block;
    background: rgba(99, 102, 241, 0.15);
    color: #a5b4fc;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 1.4px;
    margin-bottom: 16px;
    border: 1px solid rgba(129, 140, 248, 0.35);
}
.hero-title {
    font-size: 48px;
    font-weight: 800;
    letter-spacing: -1.8px;
    line-height: 1.1;
    margin-bottom: 12px;
    background: linear-gradient(135deg, #a5b4fc 0%, #22d3ee 50%, #f472b6 100%);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-subtitle {
    font-size: 16.5px;
    color: #94a3b8;
    line-height: 1.7;
    max-width: 640px;
}

/* ---------- Section headings ---------- */
.section-heading {
    color: #f1f5f9;
    font-size: 21px;
    font-weight: 750;
    letter-spacing: -0.4px;
    margin-bottom: 4px;
}
.section-description {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 18px;
}

/* ---------- Form card ---------- */
[data-testid="stForm"] {
    background: rgba(17, 24, 39, 0.75);
    border: 1px solid #1e293b !important;
    border-radius: 20px;
    padding: 28px 28px 22px 28px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.30);
    backdrop-filter: blur(10px);
}

label, label p {
    font-weight: 600 !important;
    color: #e2e8f0 !important;
    font-size: 14px !important;
}

.stTextInput input,
.stTextArea textarea {
    background-color: #0b1224 !important;
    border: 1px solid #243049 !important;
    border-radius: 12px !important;
    color: #f1f5f9 !important;
    font-size: 14.5px !important;
    padding: 12px 14px !important;
    transition: all 0.2s ease;
    caret-color: #22d3ee;
}
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #5b6b85 !important;
    opacity: 1 !important;
}
.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #818cf8 !important;
    box-shadow: 0 0 0 4px rgba(129, 140, 248, 0.18) !important;
}
[data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="base-input"] {
    border: none !important;
    background: transparent !important;
}

/* ---------- Buttons ---------- */
.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #ec4899 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 13px 22px !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    box-shadow: 0 8px 24px rgba(139, 92, 246, 0.35);
    transition: all 0.25s ease;
}
.stButton button p,
.stFormSubmitButton button p,
.stDownloadButton button p {
    color: #ffffff !important;
    font-weight: 700 !important;
}
.stButton button:hover,
.stFormSubmitButton button:hover,
.stDownloadButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 32px rgba(236, 72, 153, 0.35);
}

/* ---------- Feature cards ---------- */
.feature-card {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    background: rgba(17, 24, 39, 0.75);
    padding: 18px;
    border-radius: 16px;
    border: 1px solid #1e293b;
    margin-bottom: 12px;
    transition: all 0.25s ease;
}
.feature-card:hover {
    transform: translateY(-3px);
    border-color: rgba(34, 211, 238, 0.45);
    box-shadow: 0 12px 30px rgba(34, 211, 238, 0.10);
}
.feature-icon {
    flex-shrink: 0;
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: linear-gradient(135deg, rgba(99,102,241,0.25), rgba(34,211,238,0.20));
    border: 1px solid rgba(129, 140, 248, 0.30);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 21px;
}
.feature-title {
    color: #f1f5f9;
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 3px;
}
.feature-text {
    color: #94a3b8;
    font-size: 13.5px;
    line-height: 1.55;
}

/* ---------- Report header ---------- */
.report-header {
    background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 45%, #db2777 100%);
    border-radius: 20px;
    padding: 28px 32px;
    margin: 10px 0 24px 0;
    box-shadow: 0 16px 40px rgba(124, 58, 237, 0.35);
}
.report-title {
    color: #ffffff;
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -0.5px;
    margin-bottom: 4px;
}
.report-subtitle {
    color: rgba(255, 255, 255, 0.85);
    font-size: 14.5px;
}

/* ---------- Tabs ---------- */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background: rgba(17, 24, 39, 0.75);
    padding: 6px;
    border-radius: 14px;
    border: 1px solid #1e293b;
    overflow-x: auto;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 10px;
    padding: 10px 18px;
    height: auto;
}
.stTabs [data-baseweb="tab"] p {
    color: #94a3b8;
    font-weight: 600;
    font-size: 14px;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(99,102,241,0.30), rgba(34,211,238,0.18)) !important;
}
.stTabs [aria-selected="true"] p { color: #ffffff !important; }
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] { display: none; }

.stTabs [data-baseweb="tab-panel"] {
    background: rgba(17, 24, 39, 0.75);
    border: 1px solid #1e293b;
    border-radius: 18px;
    padding: 28px 32px;
    margin-top: 14px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.30);
}

/* ---------- Alerts, spinner, divider ---------- */
[data-testid="stAlert"] { border-radius: 12px; }
[data-testid="stAlert"] p { color: #f1f5f9 !important; }
[data-testid="stSpinner"] p { color: #a5b4fc !important; }
hr { border-color: #1e293b !important; margin: 2rem 0 !important; }

/* ---------- Footer ---------- */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 12.5px;
    line-height: 1.7;
    padding-top: 40px;
}

/* ---------- Mobile ---------- */
@media (max-width: 768px) {
    .hero { padding: 26px 22px; }
    .hero-title { font-size: 34px; }
    [data-testid="stForm"] { padding: 20px 18px; }
    .stTabs [data-baseweb="tab-panel"] { padding: 18px; }
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# API CONFIGURATION
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY not found. Please check your .env file.")
    st.stop()


# --------------------------------------------------
# MODEL SETUP
# --------------------------------------------------

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)

parser = StrOutputParser()


# --------------------------------------------------
# HERO SECTION
# (HTML bina indentation ke, warna code block ban jata hai)
# --------------------------------------------------

st.markdown("""
<div class="hero">
<div class="brand-badge">✦ CAREER INTELLIGENCE PLATFORM</div>
<div class="hero-title">CareerLens 🎓</div>
<div class="hero-subtitle">
Discover your potential. Identify skill gaps. Build your personalized career roadmap.<br>
Your AI-powered career planning assistant.
</div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# MAIN LAYOUT
# --------------------------------------------------

left_col, right_col = st.columns([1.25, 0.75], gap="large")


# --------------------------------------------------
# STUDENT INPUT FORM
# --------------------------------------------------

with left_col:

    st.markdown(
        '<div class="section-heading">Create Your Career Profile</div>'
        '<div class="section-description">Fill in your details to receive personalized career insights.</div>',
        unsafe_allow_html=True
    )

    with st.form("student_form", border=False):

        name = st.text_input("Full Name", placeholder="e.g. Rahul Sharma")

        education = st.text_input("Education", placeholder="e.g. BCA, Computer Science")

        skills_known = st.text_area(
            "Current Skills",
            placeholder="e.g. Python, SQL, Excel, HTML, CSS",
            height=100
        )

        interests = st.text_area(
            "Career Interests",
            placeholder="e.g. Data Science, AI, Web Development",
            height=85
        )

        projects = st.text_area(
            "Projects / Experience",
            placeholder="Describe your projects, internships or practical experience...",
            height=110
        )

        submitted = st.form_submit_button(
            "🚀 Analyze My Career",
            use_container_width=True
        )


# --------------------------------------------------
# RIGHT SIDE INFORMATION
# --------------------------------------------------

with right_col:

    st.markdown(
        '<div class="section-heading">What You Will Get</div>'
        '<div class="section-description">Your complete career analysis in one place.</div>',
        unsafe_allow_html=True
    )

    features = [
        ("👤", "Professional Profile",
         "Generate a professional summary based on your education and experience."),
        ("💻", "Technical Skills",
         "Identify and organize your existing technical skills."),
        ("🎯", "Career Recommendations",
         "Discover 3 suitable job roles based on your profile."),
        ("🔍", "Skill Gap Analysis",
         "Understand which important skills you need to develop."),
        ("🗺️", "6-Month Roadmap",
         "Get a structured learning plan to move towards your career goals."),
    ]

    cards_html = ""
    for icon, title, description in features:
        cards_html += (
            f'<div class="feature-card">'
            f'<div class="feature-icon">{icon}</div>'
            f'<div><div class="feature-title">{title}</div>'
            f'<div class="feature-text">{description}</div></div>'
            f'</div>'
        )

    st.markdown(cards_html, unsafe_allow_html=True)


# --------------------------------------------------
# CAREER ANALYSIS LOGIC (same as before)
# --------------------------------------------------

if submitted:

    if not all([
        name.strip(),
        education.strip(),
        skills_known.strip(),
        interests.strip(),
        projects.strip()
    ]):

        st.warning("Please complete all fields before starting your analysis.")

    else:

        student_profile = f"""
        Name: {name}
        Education: {education}
        Skills: {skills_known}
        Interests: {interests}
        Projects: {projects}
        """

        try:

            with st.spinner("Analyzing your profile and building your career roadmap..."):

                # 1. PROFILE SUMMARY
                summary_prompt = ChatPromptTemplate.from_template(
                    """
                    You are a professional career counsellor.

                    Write a professional profile summary
                    (3 to 4 lines) for this student.

                    Student details:
                    {profile}
                    """
                )
                summary_chain = summary_prompt | model | parser
                summary = summary_chain.invoke({"profile": student_profile})

                # 2. TECHNICAL SKILLS
                skills_prompt = ChatPromptTemplate.from_template(
                    """
                    From the student details below, list the technical
                    skills the student already has.

                    Give a simple and organized bullet list.

                    Student details:
                    {profile}
                    """
                )
                skills_chain = skills_prompt | model | parser
                skills = skills_chain.invoke({"profile": student_profile})

                # 3. CAREER RECOMMENDATIONS
                roles_prompt = ChatPromptTemplate.from_template(
                    """
                    Student details:
                    {profile}

                    Technical skills:
                    {skills}

                    Recommend 3 suitable job roles for this student.

                    For each role, explain briefly why it suits the student.
                    """
                )
                roles_chain = roles_prompt | model | parser
                roles = roles_chain.invoke({
                    "profile": student_profile,
                    "skills": skills
                })

                # 4. SKILL GAP ANALYSIS
                gaps_prompt = ChatPromptTemplate.from_template(
                    """
                    Student details:
                    {profile}

                    Current skills:
                    {skills}

                    Recommended job roles:
                    {roles}

                    List the skills this student is missing
                    for these recommended roles.

                    Give a simple bullet list of skill gaps.
                    """
                )
                gaps_chain = gaps_prompt | model | parser
                gaps = gaps_chain.invoke({
                    "profile": student_profile,
                    "skills": skills,
                    "roles": roles
                })

                # 5. SIX-MONTH ROADMAP
                roadmap_prompt = ChatPromptTemplate.from_template(
                    """
                    Skill gaps:
                    {gaps}

                    Target job roles:
                    {roles}

                    Suggest a practical month-wise learning roadmap
                    for 6 months to fill these skill gaps.

                    Include important topics and practical projects.
                    """
                )
                roadmap_chain = roadmap_prompt | model | parser
                roadmap = roadmap_chain.invoke({
                    "gaps": gaps,
                    "roles": roles
                })

                # SAVE RESULTS
                st.session_state["career_result"] = {
                    "name": name,
                    "summary": summary,
                    "skills": skills,
                    "roles": roles,
                    "gaps": gaps,
                    "roadmap": roadmap
                }

            st.success("Your career analysis is ready!")

        except Exception as e:

            st.error(f"Something went wrong: {str(e)}")


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

if "career_result" in st.session_state:

    result = st.session_state["career_result"]

    st.divider()

    st.markdown(
        f'<div class="report-header">'
        f'<div class="report-title">👋 Hello, {result["name"]}! Your Career Analysis Report ✨</div>'
        f'<div class="report-subtitle">Here are your personalized career insights. Explore each section below.</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👤 Profile",
        "💻 Skills",
        "🎯 Job Roles",
        "🔍 Skill Gaps",
        "🗺️ Roadmap"
    ])

    with tab1:
        st.markdown("### Professional Profile")
        st.markdown(
            '<div class="section-description">Your AI-generated professional introduction.</div>',
            unsafe_allow_html=True
        )
        st.markdown(result["summary"])

    with tab2:
        st.markdown("### Your Technical Skills")
        st.markdown(result["skills"])

    with tab3:
        st.markdown("### Recommended Career Paths")
        st.markdown(result["roles"])

    with tab4:
        st.markdown("### Skills You Need to Develop")
        st.markdown(result["gaps"])

    with tab5:
        st.markdown("### Your 6-Month Learning Journey")
        st.markdown(result["roadmap"])


    # --------------------------------------------------
    # DOWNLOAD REPORT
    # --------------------------------------------------

    report = f"""
CAREERLENS - STUDENT CAREER ANALYSIS REPORT

Student Name: {result['name']}

----------------------------------------
1. PROFESSIONAL PROFILE
----------------------------------------

{result['summary']}


----------------------------------------
2. TECHNICAL SKILLS
----------------------------------------

{result['skills']}


----------------------------------------
3. RECOMMENDED JOB ROLES
----------------------------------------

{result['roles']}


----------------------------------------
4. SKILL GAP ANALYSIS
----------------------------------------

{result['gaps']}


----------------------------------------
5. SIX-MONTH LEARNING ROADMAP
----------------------------------------

{result['roadmap']}

----------------------------------------
Generated by CareerLens AI
    """

    st.markdown("<br>", unsafe_allow_html=True)

    download_col, empty_col = st.columns([1, 2])

    with download_col:
        st.download_button(
            label="⬇️ Download Career Report",
            data=report,
            file_name=f"{result['name'].replace(' ', '_')}_Career_Report.txt",
            mime="text/plain",
            use_container_width=True
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    '<div class="footer">'
    'CareerLens AI · Built with Streamlit &amp; LangChain<br>'
    'Turning student potential into career possibilities.'
    '</div>',
    unsafe_allow_html=True
)