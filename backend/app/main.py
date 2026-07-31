from fastapi import FastAPI

from app.routers import (
    root,
    auth,
    dashboard,
    profile,
    projects,
    resume,
    skills,
    certificates,
    applications,
    goals,
)

app = FastAPI(
    title="Nexus API",
    description="Backend API for Nexus",
    version="1.0.0",
)

app.include_router(root.router)
app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(profile.router)
app.include_router(projects.router)
app.include_router(resume.router)
app.include_router(skills.router)
app.include_router(certificates.router)
app.include_router(applications.router)
app.include_router(goals.router)