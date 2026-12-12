
from src.cold_outreach.models import (
    EvidenceItem,
    ICPProfile,
    OutreachAngle,
    ColdEmail
)


# ==========================================
# TEST 1: CREATE EVIDENCE
# ==========================================

evidence1 = EvidenceItem(
    quote="The company is expanding its AI capabilities.",
    url="https://example.com/news1",
    publisher="Example News",
    publication_date="2026-11-15",
    verification_status="verified",
    source_independence="independent",
    what_it_proves="The company is expanding its AI capabilities."
)

evidence2 = EvidenceItem(
    quote="The company is hiring data professionals.",
    url="https://example.com/jobs",
    publisher="Example Careers",
    publication_date="Not available",
    verification_status="unverified",
    source_independence="unknown",
    what_it_proves="The company has advertised roles for data professionals."
)

print("Evidence models created successfully!")


# ==========================================
# TEST 2: CREATE PROSPECT PROFILE
# ==========================================

prospect = ICPProfile(
    prospect_name="ABC Technologies",
    prospect_type="company",
    industry="Technology",

    pain_point="The company may need AI-skilled employees.",

    pain_point_status="hypothesis",

    potential_training_opportunity=(
        "AI and Machine Learning training "
        "for employees."
    ),

    evidence=[evidence1, evidence2],

    confidence="medium",

    target_audience="Head of Learning and Development",

    research_limitations=[
        "The company's exact training requirements are not confirmed.",
        "Hiring data professionals does not prove an existing skill gap."
    ]
)


# ==========================================
# TEST 3: CREATE OUTREACH STRATEGY
# ==========================================

strategy = OutreachAngle(
    pain_point="Employees may need AI skills.",

    documented_facts=[
        "The company is expanding its AI capabilities."
    ],

    research_limitations=[
        "The employee skill gap has not been confirmed."
    ],

    training_need_classification="hypothesis",

    recommended_offering="AI and Machine Learning Training",

    solution_mechanism="Structured practical AI training.",

    proof_point="No verified proof point available",

    recommended_outreach_approach=(
        "Exploratory conversation about AI learning priorities."
    ),

    what_to_avoid=[
        "Generic sales claims",
        "Unsupported promises"
    ]
)


# ==========================================
# TEST 4: CREATE COLD EMAIL
# ==========================================

email = ColdEmail(
    subject="AI skill development at ABC Technologies",

    email_body=(
        "I noticed your company is expanding its AI capabilities. "
        "Our AI training program helps teams develop practical machine learning skills. "
        "Would you be open to a brief conversation about your team's learning goals?"
    ),

    call_to_action="Would you be open to a brief conversation?",

    personalization_hook="Company AI expansion"

    # Word count is calculated automatically by Python.
)


# ==========================================
# TEST 5: PRINT RESULTS
# ==========================================

print("\nPROSPECT PROFILE:")
print(prospect.model_dump())

print("\nOUTREACH STRATEGY:")
print(strategy.model_dump())

print("\nCOLD EMAIL:")
print(email.model_dump())

print("\nAll model tests completed successfully!")
