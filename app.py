import streamlit as st
import pandas as pd
from config import APP_TITLE, DB_PATH
from database.db_manager import DatabaseManager
from auth.authenticator import Authenticator
from api.remotive_client import RemotiveClient
from scrapers.web_scraper import PythonOrgScraper
from visualization.charts import ChartManager
from utils.exceptions import JobDashException

# Initialize backend objects (OOP Requirement)
db = DatabaseManager(DB_PATH)
auth = Authenticator(db)
api_client = RemotiveClient()
scraper = PythonOrgScraper()

st.set_page_config(page_title=APP_TITLE, layout="wide")


def calculate_match_score(job: dict, user_skills: list) -> int:
    """
    ORIGINALITY FEATURE:
    Calculates a compatibility percentage between user skills and job data.
    """
    if not user_skills:
        return 0
    text = f"{job.get('title', '')} {job.get('description', '')} {job.get('skills', '')}".lower()
    matches = sum(1 for skill in user_skills if skill.lower() in text)
    return min(100, int((matches / len(user_skills)) * 100))


def main():
    # ============================================
    # AUTHENTICATION GATE (Functionality + Auth)
    # ============================================
    if not auth.is_logged_in():
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.title(f"💼 {APP_TITLE}")
            st.info("Please login or register to access the job market insights.")

            login_tab, reg_tab = st.tabs(["Existing User: Login", "New User: Register"])

            with login_tab:
                u = st.text_input("Username", key="login_u")
                p = st.text_input("Password", type="password", key="login_p")
                if st.button("Log In", use_container_width=True):
                    try:
                        auth.login(u, p)
                        st.success("Access Granted!")
                        st.rerun()
                    except JobDashException as e:
                        st.error(f"Access Denied: {e}")

            with reg_tab:
                ru = st.text_input("Choose Username", key="reg_u")
                rp = st.text_input("Choose Password", type="password", key="reg_p")
                if st.button("Create Account", use_container_width=True):
                    try:
                        auth.register(ru, rp)
                        st.success("Account created! You can now login.")
                    except JobDashException as e:
                        st.error(f"Registration Error: {e}")
        return  # STOP here if not logged in

    # ============================================
    # AUTHENTICATED DASHBOARD
    # ============================================
    with st.sidebar:
        st.header("👤 Profile")
        st.write(f"Logged in as: **{st.session_state['user']['username']}**")
        st.write(f"Role: `{st.session_state['user']['role']}`")

        st.divider()
        st.subheader("🎯 Smart Matching (Original Feature)")
        skills_input = st.text_area(
            "Your Skills (comma separated)",
            "Python, SQL, Data Analysis, Machine Learning"
        )
        user_skills = [s.strip() for s in skills_input.split(",") if s.strip()]
        st.caption(f"Tracking {len(user_skills)} skills for matching.")

        st.divider()
        if st.button("Logout", use_container_width=True):
            auth.logout()
            st.rerun()

    st.title(f"🚀 {APP_TITLE} Dashboard")

    tab_board, tab_viz, tab_tracker = st.tabs([
        "🔍 Real-Time Job Board",
        "📊 Market Analytics",
        "📑 My Tracking List"
    ])

    # ============================================
    # TAB 1: JOB BOARD (Loops + Conditionals + API + Scraping)
    # ============================================
    with tab_board:
        st.subheader("Aggregate Job Listings")

        c1, c2 = st.columns(2)
        with c1:
            if st.button("🔄 Sync Remotive API Jobs", use_container_width=True):
                with st.spinner("Calling external API..."):
                    try:
                        jobs = api_client.get_remote_jobs(limit=20)
                        count = 0
                        for j in jobs:
                            if db.insert_job(j.to_dict()):
                                count += 1
                        st.toast(f"Success: {count} new API jobs imported!")
                    except JobDashException as e:
                        st.error(e)

        with c2:
            if st.button("🌐 Scrape Python.org Jobs", use_container_width=True):
                with st.spinner("Scraping website..."):
                    try:
                        scraped = scraper.scrape()
                        count = 0
                        for sj in scraped:
                            if db.insert_job(sj.to_dict()):
                                count += 1
                        st.toast(f"Scraped {count} new listings!")
                    except JobDashException as e:
                        st.error(e)

        st.divider()

        all_jobs = db.get_all_jobs()

        if not all_jobs:
            st.warning("No data found. Use the sync buttons above to populate the database.")
        else:
            for job in all_jobs:
                score = calculate_match_score(job, user_skills)

                # Conditional color coding (Conditional Statements)
                if score >= 70:
                    score_icon = "🟢"
                elif score >= 40:
                    score_icon = "🟡"
                else:
                    score_icon = "🔴"

                with st.expander(f"{score_icon} {job['title']} @ {job['company']} (Match: {score}%)"):
                    st.progress(score / 100, text=f"Compatibility: {score}%")
                    st.write(f"📍 **Location:** {job['location']}")
                    st.write(f"🔗 **Source:** {job['source']}")
                    st.write(f"🗓️ **Posted:** {job['posted_at']}")

                    sub_c1, sub_c2 = st.columns([3, 1])
                    with sub_c1:
                        st.link_button("View Original Post", job['url'])
                    with sub_c2:
                        if st.button(f"⭐ Save Job #{job['id']}", key=f"save_{job['id']}"):
                            db.track_job(st.session_state['user']['id'], job['id'])
                            st.toast("Saved to your tracker!")

    # ============================================
    # TAB 2: ANALYTICS (Data Manipulation + Visualization)
    # ============================================
    with tab_viz:
        st.subheader("Market Trends & Insights")
        data = db.get_all_jobs()

        if len(data) < 2:
            st.info("Insufficient data for visualization. Please sync more jobs.")
        else:
            viz_c1, viz_c2 = st.columns(2)
            with viz_c1:
                fig_comp = ChartManager.jobs_by_company(data)
                if fig_comp:
                    st.plotly_chart(fig_comp, use_container_width=True)
            with viz_c2:
                fig_loc = ChartManager.jobs_by_location(data)
                if fig_loc:
                    st.plotly_chart(fig_loc, use_container_width=True)

    # ============================================
    # TAB 3: PERSONAL TRACKER (Database Management)
    # ============================================
    with tab_tracker:
        st.subheader("Your Personalized Tracker")
        tracked_jobs = db.get_tracked_jobs(st.session_state["user"]["id"])

        if not tracked_jobs:
            st.write("You haven't saved any listings yet. Browse the Job Board and click 'Save'.")
        else:
            df = pd.DataFrame(tracked_jobs)
            st.dataframe(
                df[['title', 'company', 'location', 'status']],
                use_container_width=True,
                hide_index=True
            )

            for tj in tracked_jobs:
                with st.expander(f"{tj['title']} @ {tj['company']}"):
                    st.write(f"Status: **{tj['status']}**")
                    st.link_button("View Job", tj["url"])


if __name__ == "__main__":
    main()