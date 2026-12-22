import os
import logging

import psycopg
from psycopg.types.json import Jsonb
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict

app = FastAPI(
    title="DevOps Insider Readiness Analyzer",
    version="1.0.0"
)

logger = logging.getLogger(__name__)

SKILL_NAMES = {
    "linux": "Linux & Networking",
    "cloud": "Azure Cloud",
    "terraform": "Terraform",
    "cicd": "Git & CI/CD",
    "containers": "Docker & Kubernetes",
    "scripting": "Python & Scripting",
    "security": "DevSecOps & Security",
    "monitoring": "Monitoring & Troubleshooting",
    "ai": "AI Tools & Automation",
    "mlops": "MLOps & AIOps",
    "communication": "Communication & Interview Skills"
}

ROADMAP = {
    "linux": "Practice Linux commands, networking and troubleshooting.",
    "cloud": "Build Azure infrastructure through hands-on labs.",
    "terraform": "Practice reusable Terraform modules and remote state.",
    "cicd": "Build multi-stage Azure DevOps YAML pipelines.",
    "containers": "Practice Docker and Kubernetes deployments.",
    "scripting": "Learn Python, Bash and PowerShell automation.",
    "security": "Learn SAST, DAST, SCA and secret scanning.",
    "monitoring": "Practice application monitoring and incident resolution.",
    "ai": "Learn AI-assisted automation and validate generated code.",
    "mlops": "Practice ML model deployment and monitoring workflows.",
    "communication": "Practice mock interviews and technical explanations."
}

class Skills(BaseModel):
    model_config = ConfigDict(extra="forbid")

    linux: int = Field(ge=0, le=5)
    cloud: int = Field(ge=0, le=5)
    terraform: int = Field(ge=0, le=5)
    cicd: int = Field(ge=0, le=5)
    containers: int = Field(ge=0, le=5)
    scripting: int = Field(ge=0, le=5)
    security: int = Field(ge=0, le=5)
    monitoring: int = Field(ge=0, le=5)
    ai: int = Field(ge=0, le=5)
    mlops: int = Field(ge=0, le=5)
    communication: int = Field(ge=0, le=5)

class Assessment(BaseModel):
    experience: int = Field(ge=0, le=50)
    skills: Skills

def get_connection():
    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL is not configured.")

    return psycopg.connect(database_url, connect_timeout=5)

def calculate_scores(skills):

    core_skills = [
        "linux",
        "cloud",
        "terraform",
        "cicd",
        "containers",
        "scripting",
        "security",
        "monitoring",
        "communication"
    ]

    readiness = round(
        sum(skills[key] for key in core_skills)
        / (len(core_skills) * 5) * 100
    )

    ai_readiness = round(
        (
            skills["ai"] * 0.4
            + skills["mlops"] * 0.35
            + skills["scripting"] * 0.25
        ) / 5 * 100
    )

    weak_skills = sorted(
        [key for key in skills if skills[key] < 3],
        key=lambda key: skills[key]
    )

    gaps = [SKILL_NAMES[key] for key in weak_skills]

    roadmap = [
        ROADMAP[key] for key in weak_skills[:5]
    ]

    if not gaps:
        gaps = ["No foundational skill gaps identified."]

    if not roadmap:
        roadmap = [
            "Work on advanced real-world DevOps projects.",
            "Continue monitoring AI and cloud technology changes."
        ]

    return {
        "readiness": readiness,
        "ai_readiness": ai_readiness,
        "gaps": gaps,
        "roadmap": roadmap
    }

@app.get("/api/health")
def health_check():
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1")

        return {
            "status": "healthy",
            "application": "DevOps Insider Analyzer",
            "database": "connected"
        }

    except (psycopg.Error, RuntimeError):
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )

@app.post("/api/analyze")
def analyze(data: Assessment):

    skills = data.skills.model_dump()
    result = calculate_scores(skills)

    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO assessments
                    (experience, skills, readiness, ai_readiness)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (
                        data.experience,
                        Jsonb(skills),
                        result["readiness"],
                        result["ai_readiness"]
                    )
                )

    except (psycopg.Error, RuntimeError):
        logger.error("Unable to save assessment to database")
        raise HTTPException(
            status_code=503,
            detail="Unable to save assessment"
        )

    return result