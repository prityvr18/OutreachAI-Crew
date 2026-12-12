
from typing import Literal

from pydantic import (
    BaseModel,
    Field,
    field_validator,
    model_validator
)


# ==========================================
# MODEL 1: EVIDENCE ITEM
# ==========================================

class EvidenceItem(BaseModel):
    # WHAT: Stores one research evidence item.
    # WHY: Every research claim should have a traceable source.
    # HOW: Stores the exact quote, URL and verification details.

    quote: str = Field(
        min_length=1,
        description="Exact quotation extracted from the accessible source page"
    )

    url: str = Field(
        min_length=1,
        description="Exact source URL returned by the search tool"
    )

    publisher: str = Field(
        min_length=1,
        description="Name of the website or publisher"
    )

    publication_date: str = Field(
        min_length=1,
        description="Publication date, or 'Not available'"
    )

    verification_status: Literal["verified", "unverified"]

    source_independence: Literal[
        "independent",
        "same_original_report",
        "unknown"
    ]

    what_it_proves: str = Field(
        min_length=1,
        description="What this evidence actually establishes"
    )


# ==========================================
# MODEL 2: ICP PROFILE
# ==========================================

class ICPProfile(BaseModel):
    # WHAT: Stores the researched prospect's profile.
    # WHY: Helps identify suitable potential customers.
    # HOW: Combines prospect details, pain points and evidence.

    prospect_name: str = Field(min_length=1)

    prospect_type: Literal["company", "person"]

    industry: str = Field(min_length=1)

    pain_point: str = Field(min_length=1)

    pain_point_status: Literal[
        "documented",
        "interpretation",
        "hypothesis"
    ]

    potential_training_opportunity: str = Field(
        min_length=1
    )

    evidence: list[EvidenceItem] = Field(
        min_length=2,
        description="At least two evidence items"
    )

    confidence: Literal["low", "medium", "high"]

    target_audience: str = Field(min_length=1)

    research_limitations: list[str] = Field(
        default_factory=list
    )

    # Validate important text fields.

    @field_validator(
        "prospect_name",
        "industry",
        "pain_point",
        "potential_training_opportunity",
        "target_audience"
    )
    @classmethod
    def validate_non_empty_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError(
                "This field cannot be empty"
            )

        return value


# ==========================================
# MODEL 3: OUTREACH ANGLE
# ==========================================

class OutreachAngle(BaseModel):
    # WHAT: Stores the outreach strategy.
    # WHY: Ensures recommendations are based on prospect research.
    # HOW: Connects the pain point, training opportunity and offering.

    pain_point: str = Field(min_length=1)

    documented_facts: list[str] = Field(
        default_factory=list,
        description="Facts supported by prospect research"
    )

    research_limitations: list[str] = Field(
        default_factory=list,
        description="Limitations identified during prospect research"
    )

    training_need_classification: Literal[
        "documented",
        "interpretation",
        "hypothesis"
    ]

    recommended_offering: str = Field(
        min_length=1,
        description="Catalogue offering or No suitable offering found"
    )

    solution_mechanism: str = Field(
        min_length=1,
        description="How the offering addresses the pain point, or Not applicable"
    )

    proof_point: str = Field(
        min_length=1,
        description="Verified proof point or No verified proof point available"
    )

    recommended_outreach_approach: str = Field(
        min_length=1,
        description="Recommended approach for contacting the prospect"
    )

    what_to_avoid: list[str] = Field(
        default_factory=list,
        description="Unsupported claims and statements to avoid"
    )

    @field_validator(
        "pain_point",
        "recommended_offering",
        "solution_mechanism",
        "proof_point",
        "recommended_outreach_approach"
    )
    @classmethod
    def validate_non_empty_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError(
                "This field cannot be empty"
            )

        return value


# ==========================================
# MODEL 4: COLD EMAIL
# ==========================================

class ColdEmail(BaseModel):
    # WHAT: Stores the final personalized outreach email.
    # WHY: Ensures the generated email follows our requirements.
    # HOW: Validates the subject, body, CTA and word count.

    subject: str = Field(
        min_length=1,
        max_length=120,
        description="Subject line of the cold email"
    )

    email_body: str = Field(
        min_length=1,
        description="Complete personalized cold email content"
    )

    call_to_action: str = Field(
        min_length=1,
        description="Next action requested from the prospect"
    )

    personalization_hook: str = Field(
        min_length=1,
        description="Research detail used to personalize the email"
    )

    # Python calculates this automatically.
    # The LLM does not need to provide the count.

    word_count: int = Field(
        default=0,
        ge=1,
        le=75,
        description="Automatically calculated word count of email body"
    )

    @field_validator(
        "subject",
        "email_body",
        "call_to_action",
        "personalization_hook"
    )
    @classmethod
    def validate_non_empty_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError(
                "This field cannot be empty"
            )

        return value

    @model_validator(mode="after")
    def validate_email_requirements(self):
        # WHAT: Calculate actual words in the email.
        # WHY: Avoid incorrect word counts generated by the LLM.
        # HOW: Split the email body into words and count them.

        actual_word_count = len(self.email_body.split())

        self.word_count = actual_word_count

        if actual_word_count > 75:
            raise ValueError(
                "Email body must not exceed 75 words"
            )

        # Ensure the email contains exactly 3 sentences.

        sentence_count = sum(
            self.email_body.count(mark)
            for mark in [".", "!", "?"]
        )

        if sentence_count != 3:
            raise ValueError(
                "Email body must contain exactly 3 sentences"
            )

        return self
