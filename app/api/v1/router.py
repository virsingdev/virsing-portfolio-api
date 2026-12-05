from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    contact,
    posts,
    profile,
    projects,
    resume,
)

api_router = APIRouter()

# Authentication
api_router.include_router(auth.router)

# Portfolio profile
api_router.include_router(profile.router)

# Portfolio projects
api_router.include_router(projects.router)

# Resume: experience, education, and skills
api_router.include_router(resume.router)

# Blog posts
api_router.include_router(posts.router)

# Contact messages
api_router.include_router(contact.router)