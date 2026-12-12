
import streamlit as st

from src.cold_outreach.crew import ColdOutreachCrew


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="OutreachIQ | AI Sales Intelligence",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* APP BACKGROUND */

.stApp {
    background: #0B1120;
    color: #E5E7EB;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #253047;
}

section[data-testid="stSidebar"] * {
    color: #E5E7EB;
}

section[data-testid="stSidebar"] label {
    color: #CBD5E1 !important;
}

section[data-testid="stSidebar"] input,
section[data-testid="stSidebar"] textarea {
    background: #F8FAFC !important;
    color: #111827 !important;
    border-radius: 8px !important;
}

section[data-testid="stSidebar"] input::placeholder,
section[data-testid="stSidebar"] textarea::placeholder {
    color: #64748B !important;
}

section[data-testid="stSidebar"] [data-testid="stForm"] {
    border: none;
}

/* BRAND */

.brand-name {
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -0.8px;
    color: #FFFFFF;
}

.brand-accent {
    color: #60A5FA;
}

.brand-caption {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 3px;
}

/* TOP HEADER */

.top-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.top-eyebrow {
    color: #60A5FA;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.top-title {
    font-size: 23px;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 5px;
}

/* HERO */

.hero-banner {
    background:
        radial-gradient(
            circle at 90% 10%,
            rgba(59,130,246,0.30),
            transparent 35%
        ),
        linear-gradient(
            120deg,
            #14213D,
            #172F59 60%,
            #1D3F83
        );
    border: 1px solid #294777;
    border-radius: 18px;
    padding: 42px 44px;
    margin-bottom: 30px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.22);
}

.hero-label {
    color: #93C5FD !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    letter-spacing: 2px;
    margin-bottom: 17px;
}

.hero-title {
    color: #FFFFFF !important;
    font-size: 38px !important;
    font-weight: 800 !important;
    line-height: 1.2 !important;
    letter-spacing: -1.2px;
    margin: 0 0 16px 0 !important;
}

.hero-description {
    color: #D1DDF1 !important;
    font-size: 15px !important;
    line-height: 1.8 !important;
    max-width: 760px;
    margin: 0 !important;
}

/* WORKFLOW */

.workflow-heading {
    color: #F8FAFC;
    font-size: 19px;
    font-weight: 700;
    margin: 5px 0 15px 0;
}

.workflow-container {
    display: flex;
    align-items: center;
    gap: 12px;
    background: #111C30;
    border: 1px solid #26364F;
    border-radius: 13px;
    padding: 19px 22px;
    margin-bottom: 30px;
}

.workflow-step {
    flex: 1;
    display: flex;
    align-items: center;
    gap: 12px;
}

.workflow-number {
    min-width: 36px;
    height: 36px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #1E3A65;
    border: 1px solid #315A91;
    border-radius: 10px;
    color: #93C5FD;
    font-weight: 800;
    font-size: 13px;
}

.workflow-name {
    color: #F1F5F9;
    font-size: 13px;
    font-weight: 650;
}

.workflow-subtitle {
    color: #8292AA;
    font-size: 11px;
    margin-top: 3px;
}

.workflow-arrow {
    color: #5276A8;
    font-size: 20px;
}

/* SECTION HEADINGS */

.section-heading {
    color: #F8FAFC;
    font-size: 21px;
    font-weight: 750;
    margin-bottom: 5px;
}

.section-description {
    color: #94A3B8;
    font-size: 13px;
    margin-bottom: 18px;
}

/* RESULT PANELS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #111C30;
    border-color: #293950 !important;
    border-radius: 12px;
}

/* TEXT */

.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #E5E7EB;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(110deg, #2563EB, #3B82F6);
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    min-height: 45px;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #1D4ED8;
    border: none;
    transform: translateY(-1px);
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 24px;
    border-bottom: 1px solid #293950;
}

.stTabs [data-baseweb="tab"] {
    color: #94A3B8 !important;
    font-weight: 650;
}

.stTabs [aria-selected="true"] {
    color: #60A5FA !important;
}

/* INPUTS */

.stApp input,
.stApp textarea {
    border-radius: 8px;
}

/* METRICS */

[data-testid="stMetric"] {
    background: #111C30;
    border: 1px solid #293950;
    border-radius: 10px;
    padding: 14px;
}

/* LINKS */

.stApp a {
    color: #60A5FA;
}

/* RESPONSIVE */

@media (max-width: 768px) {
    .hero-banner {
        padding: 28px 23px;
    }

    .hero-title {
        font-size: 27px !important;
    }

    .workflow-container {
        flex-direction: column;
        align-items: stretch;
    }

    .workflow-arrow {
        display: none;
    }

    .top-title {
        font-size: 19px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div class="brand-name">
        🎯 Outreach<span class="brand-accent">IQ</span>
    </div>
    <div class="brand-caption">
        AI-powered sales intelligence workspace
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Prospect Discovery")

    st.caption(
        "Define your ideal prospect to begin AI-powered research."
    )

    with st.form("prospect_form"):

        industry = st.text_input(
            "Industry",
            placeholder="e.g. Healthcare"
        )

        region = st.text_input(
            "Target region",
            placeholder="e.g. India"
        )

        seed_hint = st.text_area(
            "Research instructions",
            placeholder=(
                "Describe the companies, business needs, "
                "or opportunities you want to discover..."
            ),
            height=120
        )

        submitted = st.form_submit_button(
            "Generate Outreach  →",
            use_container_width=True
        )

    st.divider()

    st.markdown("### Platform Workflow")

    st.markdown("""
    <div style="line-height:2.5;font-size:13px;">
        <div>🔍 &nbsp; Prospect Research</div>
        <div>🧠 &nbsp; Outreach Strategy</div>
        <div>✉️ &nbsp; Email Generation</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("Powered by CrewAI · Google Gemini · Serper")


# ==========================================
# MAIN HEADER
# ==========================================

st.html("""
<div style="margin-bottom:25px;">
    <div style="
        color:#60A5FA;
        font-size:11px;
        font-weight:700;
        letter-spacing:2px;">
        SALES AUTOMATION WORKSPACE
    </div>
    <div style="
        color:#F8FAFC;
        font-size:23px;
        font-weight:700;
        margin-top:5px;">
        AI Sales Intelligence Platform
    </div>
</div>
""")

## ==========================================
# HERO BANNER
# ==========================================

st.html("""
<div style="
    background:linear-gradient(120deg,#14213D,#172F59,#1D3F83);
    border:1px solid #294777;
    border-radius:18px;
    padding:42px;
    margin-bottom:30px;
    box-shadow:0 15px 40px rgba(0,0,0,0.22);
">
    <div style="
        color:#93C5FD;
        font-size:12px;
        font-weight:700;
        letter-spacing:2px;
        margin-bottom:17px;">
        INTELLIGENT OUTREACH · POWERED BY AI
    </div>

    <h1 style="
        color:white;
        font-size:38px;
        font-weight:800;
        line-height:1.2;
        margin:0 0 16px 0;">
        Turn business insights into meaningful outreach.
    </h1>

    <p style="
        color:#D1DDF1;
        font-size:15px;
        line-height:1.8;
        max-width:760px;
        margin:0;">
        Discover potential prospects, uncover documented business
        needs, build relevant outreach strategies, and generate
        evidence-based personalized emails.
    </p>
</div>
""")
# ==========================================
# WORKFLOW VISUALIZATION
# ==========================================

st.html("""
<div style="
    color:#F8FAFC;
    font-size:19px;
    font-weight:700;
    margin-bottom:15px;">
    How OutreachIQ works
</div>

<div style="
    display:flex;
    align-items:center;
    gap:12px;
    background:#111C30;
    border:1px solid #26364F;
    border-radius:13px;
    padding:22px;
    margin-bottom:30px;">

    <div style="flex:1;display:flex;align-items:center;gap:12px;">
        <div style="
            background:#1E3A65;
            border:1px solid #315A91;
            border-radius:10px;
            padding:10px 13px;
            color:#93C5FD;
            font-weight:800;">01</div>
        <div>
            <div style="color:#F1F5F9;font-weight:650;">
                Prospect Research
            </div>
            <div style="color:#8292AA;font-size:11px;">
                Discover & investigate
            </div>
        </div>
    </div>

    <div style="color:#5276A8;font-size:22px;">→</div>

    <div style="flex:1;display:flex;align-items:center;gap:12px;">
        <div style="
            background:#1E3A65;
            border:1px solid #315A91;
            border-radius:10px;
            padding:10px 13px;
            color:#93C5FD;
            font-weight:800;">02</div>
        <div>
            <div style="color:#F1F5F9;font-weight:650;">
                Strategy
            </div>
            <div style="color:#8292AA;font-size:11px;">
                Identify opportunities
            </div>
        </div>
    </div>

    <div style="color:#5276A8;font-size:22px;">→</div>

    <div style="flex:1;display:flex;align-items:center;gap:12px;">
        <div style="
            background:#1E3A65;
            border:1px solid #315A91;
            border-radius:10px;
            padding:10px 13px;
            color:#93C5FD;
            font-weight:800;">03</div>
        <div>
            <div style="color:#F1F5F9;font-weight:650;">
                Email Generation
            </div>
            <div style="color:#8292AA;font-size:11px;">
                Personalized outreach
            </div>
        </div>
    </div>

</div>
""")

# ==========================================
# GENERATE OUTREACH
# ==========================================

if submitted:

    if not industry.strip() or not region.strip():

        st.warning("Please enter both industry and target region.")

    else:

        try:

            with st.spinner(
                "AI agents are researching and preparing your outreach..."
            ):

                outreach = ColdOutreachCrew()

                result = outreach.run(
                    mode="find_prospects",
                    industry=industry,
                    region=region,
                    seed_hint=seed_hint
                )

                outputs = result.tasks_output

                research = (
                    outputs[0].pydantic
                    if outputs[0].pydantic is not None
                    else outputs[0].raw
                )

                strategy = (
                    outputs[1].pydantic
                    if outputs[1].pydantic is not None
                    else outputs[1].raw
                )

                email = (
                    outputs[2].pydantic
                    if outputs[2].pydantic is not None
                    else outputs[2].raw
                )

                st.session_state["research"] = research
                st.session_state["strategy"] = strategy
                st.session_state["email"] = email

            st.success("Outreach workflow completed successfully.")

        except Exception as error:

            error_message = str(error)

            if "in_flight_budget_exhausted" in error_message:

                st.warning(
                    "The API request budget is temporarily exhausted. "
                    "Please wait before trying again."
                )

            else:

                st.error("Unable to complete the outreach workflow.")
                st.exception(error)


# ==========================================
# DISPLAY RESULTS
# ==========================================

if "research" in st.session_state:

    research = st.session_state["research"]
    strategy = st.session_state["strategy"]
    email = st.session_state["email"]

    st.markdown("""
    <div class="section-heading">Outreach Intelligence</div>
    <div class="section-description">
        Explore the research findings, recommended strategy,
        and personalized email generated by your AI agents.
    </div>
    """, unsafe_allow_html=True)

    research_tab, strategy_tab, email_tab = st.tabs([
        "01  Research",
        "02  Strategy",
        "03  Generated Email"
    ])

    # --------------------------------------
    # RESEARCH TAB
    # --------------------------------------

    with research_tab:

        st.subheader("Prospect Intelligence")

        if hasattr(research, "prospect_name"):

            left, right = st.columns(2)

            with left:

                with st.container(border=True):

                    st.markdown("**Prospect**")
                    st.write(research.prospect_name)

                    st.markdown("**Industry**")
                    st.write(research.industry)

                    st.markdown("**Target Audience**")
                    st.write(research.target_audience)

            with right:

                with st.container(border=True):

                    st.markdown("**Identified Pain Point**")
                    st.write(research.pain_point)

                    st.markdown("**Pain Point Classification**")
                    st.write(research.pain_point_status.title())

                    st.markdown("**Potential Opportunity**")
                    st.write(research.potential_training_opportunity)

            st.divider()

            st.subheader("Research Evidence")

            for index, evidence in enumerate(research.evidence, 1):

                with st.container(border=True):

                    st.markdown(f"**Evidence {index}**")

                    st.write(f"> {evidence.quote}")

                    st.caption(
                        f"{evidence.publisher} · "
                        f"{evidence.publication_date}"
                    )

                    st.write(
                        "Verification:",
                        evidence.verification_status.title()
                    )

                    st.write(
                        "Source relationship:",
                        evidence.source_independence.replace(
                            "_", " "
                        ).title()
                    )

                    st.caption(evidence.what_it_proves)

                    st.markdown(
                        f"[View original source]({evidence.url})"
                    )

            if research.research_limitations:

                with st.expander("Research limitations"):

                    for limitation in research.research_limitations:
                        st.write(f"• {limitation}")

        else:

            st.write(research)

    # --------------------------------------
    # STRATEGY TAB
    # --------------------------------------

    with strategy_tab:

        st.subheader("Outreach Strategy")

        if hasattr(strategy, "recommended_offering"):

            with st.container(border=True):

                st.markdown("**Recommended Offering**")
                st.write(strategy.recommended_offering)

            with st.container(border=True):

                st.markdown("**Training Need Classification**")
                st.write(strategy.training_need_classification.title())

                st.markdown("**Solution Mechanism**")
                st.write(strategy.solution_mechanism)

                st.markdown("**Verified Proof Point**")
                st.write(strategy.proof_point)

                st.markdown("**Recommended Approach**")
                st.write(strategy.recommended_outreach_approach)

            if strategy.documented_facts:

                with st.expander("Documented facts"):

                    for fact in strategy.documented_facts:
                        st.write(f"• {fact}")

            if strategy.research_limitations:

                with st.expander("Research limitations"):

                    for item in strategy.research_limitations:
                        st.write(f"• {item}")

            if strategy.what_to_avoid:

                with st.expander("Claims to avoid"):

                    for item in strategy.what_to_avoid:
                        st.write(f"• {item}")

        else:

            st.write(strategy)

    # --------------------------------------
    # EMAIL TAB
    # --------------------------------------

    with email_tab:

        st.subheader("Personalized Outreach Email")

        if hasattr(email, "subject"):

            edited_subject = st.text_input(
                "Email Subject",
                value=email.subject,
                key="email_subject"
            )

            edited_body = st.text_area(
                "Email Content",
                value=email.email_body,
                height=220,
                key="email_body"
            )

            word_count = len(edited_body.split())

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Current Word Count", word_count)

            with col2:
                st.metric("Maximum Word Limit", 75)

            st.caption(
                "Review and edit the generated email before using it."
            )

            st.code(
                f"Subject: {edited_subject}\n\n{edited_body}",
                language="text"
            )

        else:

            st.write(email)


# ==========================================
# EMPTY STATE
# ==========================================

else:

    st.markdown("""
    <div class="section-heading">Ready to discover your next prospect?</div>
    <div class="section-description">
        Start by entering your target industry and region
        in the Prospect Discovery panel.
    </div>
    """, unsafe_allow_html=True)

    with st.container(border=True):

        st.markdown("### 🎯 Your AI outreach workspace is ready")

        st.write(
            "Your three specialized AI agents will collaborate "
            "to research prospects, identify business opportunities, "
            "and prepare personalized outreach."
        )

        st.caption(
            "Get started using the form in the left sidebar."
        )
