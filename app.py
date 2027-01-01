import streamlit as st
import re

from pipeline import run_research_pipeline


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Multi-Agent AI Research System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #3B82F6;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
}

.section-heading {
    font-size: 25px;
    font-weight: 700;
}

.stButton button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE INITIALIZATION
# =====================================================

if "research_result" not in st.session_state:
    st.session_state.research_result = None

if "running" not in st.session_state:
    st.session_state.running = False

if "research_started" not in st.session_state:
    st.session_state.research_started = False

if "selected_section" not in st.session_state:
    st.session_state.selected_section = "Final Report"

if "topic" not in st.session_state:
    st.session_state.topic = ""


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def render_content(content):

    if not content:
        st.info("No content available.")
        return

    if isinstance(content, list):

        for item in content:

            if isinstance(item, dict):

                text = item.get("text")

                if text:
                    st.markdown(text)
                else:
                    st.json(item)

            else:
                st.markdown(str(item))

    elif isinstance(content, str):

        st.markdown(content)

    else:

        st.write(content)


# =====================================================
# WEB SEARCH RESULTS FORMATTER
# =====================================================

def render_search_results(content):

    if not content:
        st.info("No search results available.")
        return

    if isinstance(content, list):

        for index, item in enumerate(content, 1):

            if isinstance(item, dict):


                url = item.get("url", "")

                description = (
                    item.get("description")
                    or item.get("snippet")
                    or item.get("content")
                    or item.get("text")
                    or ""
                )

                with st.container(border=True):

                    st.markdown(f"### Summary of Web Searches")

                    if url:
                        st.markdown(
                            f"[🔗 Visit Source]({url})"
                        )

                    if description:
                        st.write(description)

            else:

                st.markdown(str(item))

    else:

        st.markdown(str(content))


# =====================================================
# SCRAPED CONTENT FORMATTER
# =====================================================

def render_scraped_content(content):

    if not content:
        st.info("No scraped content available.")
        return

    if isinstance(content, list):

        render_content(content)
        return

    if not isinstance(content, str):

        st.write(content)
        return

    if not re.search(
        r"^#{1,3}\s+",
        content,
        re.MULTILINE
    ):

        st.markdown("### Extracted Web Content")

    st.markdown(content)


# =====================================================
# ADDITIONAL RESEARCH CATEGORY DETECTION
# =====================================================

def detect_research_categories(content):

    categories = {

        "🎓 Academic Research": [
            "academic research",
            "academic sources",
            "scholarly",
            "research papers",
            "journal articles",
            "peer-reviewed"
        ],

        "📰 News Research": [
            "news research",
            "news articles",
            "latest news",
            "media coverage",
            "news sources"
        ],

        "📊 Statistical Research": [
            "statistical research",
            "statistics",
            "statistical data",
            "quantitative data",
            "datasets",
            "numerical data"
        ]

    }

    if not content:
        return {}

    if isinstance(content, list):

        content = "\n".join(
            str(item.get("text", item))
            if isinstance(item, dict)
            else str(item)
            for item in content
        )

    if not isinstance(content, str):
        content = str(content)

    detected = {}

    for category, keywords in categories.items():

        for keyword in keywords:

            pattern = re.compile(
                r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                re.IGNORECASE
            )

            if pattern.search(content):

                detected[category] = content
                break

    return detected


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("## 🔬 AI Research System")

    st.caption("Multi-Agent Research System")

    st.divider()

    st.markdown("### 📂 Research Sections")

    sections = {

        "📄 Final Report": "Final Report",

        "🧐 Critic Feedback": "Critic Feedback",

        "🔎 Web Search": "Web Search Results",

        "📖 Scraped Content": "Scraped Content",

        "🧠 Additional Research": "Additional Research"

    }

    # Enable navigation only after research completes

    navigation_enabled = (
        st.session_state.research_result is not None
        and not st.session_state.running
        and not st.session_state.research_started
        and st.session_state.research_result.get("status") in [
            "completed",
            "completed_with_errors"
        ]
    )

    for label, value in sections.items():

        if st.button(

            label,

            use_container_width=True,

            type=(
                "primary"
                if st.session_state.selected_section == value
                else "secondary"
            ),

            disabled=not navigation_enabled

        ):

            st.session_state.selected_section = value

    st.divider()

    if st.session_state.running:

        st.warning("⏳ Research is running...")

    elif navigation_enabled:

        st.success("✅ Research completed")

    else:

        st.info("Start research to view research sections")

    st.divider()

    st.caption("Made by Shivin Arora")


# =====================================================
# MAIN HEADER
# =====================================================

st.markdown(
    '<div class="main-title">🔬 AI Research System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Autonomous Multi-Agent Research Workspace</div>',
    unsafe_allow_html=True
)

st.divider()


# =====================================================
# TOPIC INPUT
# =====================================================

with st.expander(
    "➕ Start New Research",
    expanded=st.session_state.research_result is None
):

    topic = st.text_area(

        "Enter your research topic",

        value=st.session_state.topic,

        placeholder=(
            "Example: Impact of Artificial Intelligence "
            "on Healthcare"
        ),

        height=100,

        disabled=st.session_state.running

    )

    start_button = st.button(

        "🚀 Generate Research Report",

        type="primary",

        use_container_width=True,

        disabled=st.session_state.running

    )


# =====================================================
# STEP 1: CLEAR OLD RESULTS AND RELOAD PAGE
# =====================================================

if start_button:

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        # Clear previous research

        st.session_state.research_result = None

        st.session_state.selected_section = "Final Report"

        # Store new topic

        st.session_state.topic = topic

        # Lock navigation

        st.session_state.running = True

        st.session_state.research_started = True

        # Reload page before starting research

        st.rerun()


# =====================================================
# STEP 2: EXECUTE RESEARCH AFTER RELOAD
# =====================================================

if st.session_state.research_started:

    st.markdown("## 📊 Research Progress")

    progress_bar = st.progress(0)

    status_text = st.empty()

    stage_text = st.empty()

    # Progress callback

    def progress_callback(stage, progress):

        progress = max(0, min(int(progress), 100))

        # Custom process names
        process_names = {
            "search": " Searching the Web",
            "reader": " Extracting from Websites",
            "additional_research": " Conducting Additional Research",
            "writer": " Generating Research Report",
            "critic": " Evaluating Research Report"
        }

        # Match process name
        display_name = process_names.get(
            stage.lower().replace(" ", "_"),
            stage
        )

        progress_bar.progress(progress)

        status_text.info(
            f"Research Progress: {progress}%"
        )

        stage_text.markdown(
            f"⚙️ Currently : **{display_name}**"
        )

    try:

        with st.spinner(
            "AI agents are conducting research..."
        ):

            result = run_research_pipeline(

                st.session_state.topic,

                progress_callback=progress_callback

            )

        # Save new research result

        st.session_state.research_result = result

        if result.get("status") == "completed":

            progress_bar.progress(100)

            status_text.success(
                "✅ Research completed successfully!"
            )

        elif result.get("status") == "completed_with_errors":

            progress_bar.progress(100)

            status_text.warning(
                "Research completed with some errors."
            )

        else:

            status_text.error(
                "Research pipeline failed."
            )

    except Exception as e:

        st.error(
            f"Unexpected error: {str(e)}"
        )

        st.session_state.research_result = {
            "status": "failed",
            "report": "",
            "feedback": "",
            "search_results": "",
            "scraped_content": "",
            "additional_research": "",
            "errors": {
                "pipeline": str(e)
            }
        }

    finally:

        # Unlock execution state

        st.session_state.running = False

        st.session_state.research_started = False

    # Reload page after research completes

    st.rerun()


# =====================================================
# DISPLAY RESEARCH RESULTS
# =====================================================

result = st.session_state.research_result


if result:

    selected = st.session_state.selected_section

    # =================================================
    # FINAL REPORT
    # =================================================

    if selected == "Final Report":

        st.markdown("## 📄 Final Research Report")

        st.caption(
            f"Research Topic: {st.session_state.topic}"
        )

        st.divider()

        report = result.get("report", "")

        if report:

            render_content(report)

            st.divider()

            st.download_button(

                label="⬇️ Download Research Report",

                data=str(report),

                file_name="research_report.md",

                mime="text/markdown",

                use_container_width=True

            )

        else:

            st.warning(
                "No final report was generated."
            )

        # Critic feedback below report

        st.divider()

        st.markdown("## 🧐 Critic Feedback")

        feedback = result.get("feedback", "")

        if feedback:

            render_content(feedback)

        else:

            st.info(
                "Critic feedback is not available."
            )

    # =================================================
    # CRITIC FEEDBACK
    # =================================================

    elif selected == "Critic Feedback":

        st.markdown("## 🧐 Critic Feedback")

        st.divider()

        render_content(
            result.get("feedback", "")
        )

    # =================================================
    # WEB SEARCH RESULTS
    # =================================================

    elif selected == "Search Results":

        st.markdown("## 🔎 Web Search Results")

        st.caption(
            "Sources and information collected by the Web Search Agent."
        )

        st.divider()

        render_search_results(
            result.get("search_results", "")
        )

    # =================================================
    # SCRAPED CONTENT
    # =================================================

    elif selected == "Scraped Content":

        st.markdown("## 📖 Scraped Web Content")

        st.caption(
            "Detailed information extracted from selected web sources."
        )

        st.divider()

        render_scraped_content(
            result.get("scraped_content", "")
        )

    # =================================================
    # ADDITIONAL RESEARCH
    # =================================================

    elif selected == "Additional Research":

        st.markdown("## 🧠 Additional Research")

        st.caption(
            "Research performed by the Research Coordinator."
        )

        st.divider()

        additional = result.get(
            "additional_research",
            ""
        )

        categories = detect_research_categories(
            additional
        )

        if categories:

            research_tabs = st.tabs(
                list(categories.keys())
            )

            for tab, (category, content) in zip(
                research_tabs,
                categories.items()
            ):

                with tab:

                    st.markdown(
                        f"### {category}"
                    )

                    render_content(content)


        elif additional:

            st.info(
                "No separate academic, news, or statistical "
                "categories were identified."
            )


        else:

            st.info(
                "No additional research available."
            )


    # =================================================
    # FOOTER
    # =================================================

    st.divider()

    st.caption(
        f"Pipeline Status: {result.get('status', 'Unknown')}"
    )


# =====================================================
# INITIAL WELCOME SCREEN
# =====================================================

else:

    st.info(
        "👋 Enter a research topic and click "
        "Generate Research Report to begin."
    )

    st.markdown("### Research Capabilities")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        - 🔎 Web Search and Source Discovery
        - 📖 Detailed Webpage Extraction
        - 🎓 Academic Research
        """)

    with col2:

        st.markdown("""
        - 📰 News Research
        - 📊 Statistical Research
        - ✍️ Automated Report Writing
        - 🧐 AI Critic Evaluation
        """)
