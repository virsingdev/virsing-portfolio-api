"""
Seed the database with realistic portfolio data for Virsing Vasava.
Run: python -m seed  (from backend/ with DATABASE_URL set)
"""
import asyncio
from datetime import date, datetime, timezone

from sqlalchemy import select

from app.core.config import get_settings
from app.core.database import AsyncSessionLocal, Base, engine
from app.core.security import get_password_hash
from app.models import (
    Education,
    Experience,
    Message,
    Post,
    Profile,
    Project,
    Skill,
    User,
)

settings = get_settings()


async def seed() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        # Admin user
        result = await db.execute(select(User).where(User.email == settings.ADMIN_EMAIL))
        if not result.scalar_one_or_none():
            db.add(
                User(
                    email=settings.ADMIN_EMAIL,
                    hashed_password=get_password_hash(settings.ADMIN_PASSWORD),
                    is_active=True,
                    is_superuser=True,
                )
            )
            print(f"✓ Admin user created: {settings.ADMIN_EMAIL}")

        # Profile
        result = await db.execute(select(Profile).limit(1))
        if not result.scalar_one_or_none():
            db.add(
                Profile(
                    full_name="Virsing Vasava",
                    tagline="Full-Stack Software Engineer building resilient APIs, automation pipelines, and polished product experiences.",
                    bio=(
                        "I design and ship full-stack systems with a bias toward clean architecture, "
                        "observability, and developer experience. My day-to-day work spans Python/FastAPI "
                        "backends, Laravel services, Next.js frontends, and AI-assisted automation with n8n "
                        "and LLMs. Based in Dubai, working remotely with teams across timezones."
                    ),
                    location="Dubai, UAE / Remote",
                    availability="Open to senior full-stack & backend roles",
                    email="hello@virsing.com",
                    github_url="https://github.com/virsing",
                    linkedin_url="https://linkedin.com/in/virsing",
                    twitter_url="https://x.com/virsing",
                    website_url="https://virsing.com",
                    hero_eyebrow="// Full-Stack Software Engineer",
                    is_available=True,
                )
            )
            print("✓ Profile seeded")

        # Projects
        result = await db.execute(select(Project).limit(1))
        if not result.scalar_one_or_none():
            projects = [
                Project(
                    title="Realtime Logistics Control Tower",
                    slug="logistics-control-tower",
                    summary="Event-driven control tower for multi-warehouse fulfillment with live ETAs and exception routing.",
                    content="## Overview\nBuilt a high-throughput event pipeline that ingests IoT + WMS events and surfaces actionable exceptions to operators.\n\n## Architecture\n- FastAPI + Redis Streams for ingestion\n- PostgreSQL for authoritative state\n- Next.js real-time dashboard via SSE\n- n8n for escalation workflows",
                    architecture="FastAPI · Redis Streams · PostgreSQL · Next.js · SSE · n8n",
                    tech_stack=["Python", "FastAPI", "PostgreSQL", "Redis", "Next.js", "Docker", "AWS"],
                    impact_metric="// 35% reduction in exception resolution time",
                    live_url="https://demo.virsing.com/logistics",
                    github_url="https://github.com/virsing/logistics-tower",
                    featured=True,
                    display_order=1,
                    is_published=True,
                ),
                Project(
                    title="AI Document Intelligence Pipeline",
                    slug="ai-document-intelligence",
                    summary="End-to-end pipeline that extracts structured data from invoices and contracts using LLMs + classical OCR.",
                    content="## Problem\nManual data entry for 10k+ monthly documents.\n\n## Solution\nHybrid OCR + LLM extraction with human-in-the-loop review UI and confidence scoring.",
                    architecture="Python · FastAPI · LangChain · PostgreSQL · React · S3",
                    tech_stack=["Python", "FastAPI", "AI / Automation", "PostgreSQL", "React", "Docker"],
                    impact_metric="// 80% reduction in manual processing hours",
                    github_url="https://github.com/virsing/doc-intel",
                    featured=True,
                    display_order=2,
                    is_published=True,
                ),
                Project(
                    title="Multi-tenant SaaS Billing Engine",
                    slug="saas-billing-engine",
                    summary="Usage-based billing and subscription engine with dunning, prorations, and tax handling.",
                    content="## Highlights\nIdempotent webhook handling, metered billing, and clean separation of ledger vs. presentation layer.",
                    tech_stack=["PHP", "Laravel", "PostgreSQL", "Redis", "Stripe", "Docker"],
                    impact_metric="// Handles 50k+ invoices / month",
                    featured=True,
                    display_order=3,
                    is_published=True,
                ),
                Project(
                    title="Internal Developer Portal",
                    slug="internal-dev-portal",
                    summary="Self-service portal for service scaffolding, secrets, and environment promotion.",
                    tech_stack=["Next.js", "FastAPI", "PostgreSQL", "Docker", "AWS"],
                    impact_metric="// Cut new service time from days to hours",
                    featured=True,
                    display_order=4,
                    is_published=True,
                ),
            ]
            db.add_all(projects)
            print("✓ Projects seeded")

        # Experience
        result = await db.execute(select(Experience).limit(1))
        if not result.scalar_one_or_none():
            experiences = [
                Experience(
                    company="Independent / Contract",
                    role="Senior Full-Stack Engineer",
                    location="Dubai, UAE (Remote)",
                    start_date=date(2023, 3, 1),
                    is_current=True,
                    description="Design and deliver full-stack systems for logistics, fintech, and internal tooling clients. Own architecture, delivery, and production operations.",
                    highlights=[
                        "Shipped event-driven control tower reducing exception handling time by 35%",
                        "Built AI document pipeline processing 10k+ documents/month",
                        "Introduced observability and CI standards across client codebases",
                    ],
                    tech_stack=["Python", "FastAPI", "Laravel", "Next.js", "PostgreSQL", "Redis", "AWS", "n8n"],
                    display_order=1,
                ),
                Experience(
                    company="ScaleOps (Stealth)",
                    role="Lead Backend Engineer",
                    location="Remote",
                    start_date=date(2021, 6, 1),
                    end_date=date(2023, 2, 28),
                    is_current=False,
                    description="Led backend and platform for a multi-tenant SaaS product. Owned API design, data modeling, and reliability.",
                    highlights=[
                        "Designed usage-based billing engine and ledger",
                        "Reduced p95 API latency by 40% through query and caching improvements",
                        "Mentored two mid-level engineers",
                    ],
                    tech_stack=["Python", "FastAPI", "PostgreSQL", "Redis", "Docker", "AWS"],
                    display_order=2,
                ),
                Experience(
                    company="Regional E-commerce Platform",
                    role="Full-Stack Developer",
                    location="India / Remote",
                    start_date=date(2018, 8, 1),
                    end_date=date(2021, 5, 31),
                    is_current=False,
                    description="Built customer-facing and internal tools on Laravel + React. Owned checkout, inventory sync, and admin dashboards.",
                    highlights=[
                        "Implemented real-time inventory sync across marketplaces",
                        "Improved checkout conversion through performance and UX work",
                    ],
                    tech_stack=["PHP", "Laravel", "MySQL", "React", "Redis"],
                    display_order=3,
                ),
            ]
            db.add_all(experiences)
            print("✓ Experience seeded")

        # Education
        result = await db.execute(select(Education).limit(1))
        if not result.scalar_one_or_none():
            db.add(
                Education(
                    institution="University of Technology",
                    degree="Bachelor of Engineering",
                    field="Computer Science & Engineering",
                    location="India",
                    start_date=date(2014, 8, 1),
                    end_date=date(2018, 6, 30),
                    description="Focus on distributed systems, databases, and software engineering practices.",
                    display_order=1,
                )
            )
            print("✓ Education seeded")

        # Skills
        result = await db.execute(select(Skill).limit(1))
        if not result.scalar_one_or_none():
            skills = [
                # Backend
                Skill(name="Python", category="Backend", proficiency=95, years=7, display_order=1),
                Skill(name="FastAPI", category="Backend", proficiency=92, years=4, display_order=2),
                Skill(name="PHP / Laravel", category="Backend", proficiency=88, years=6, display_order=3),
                Skill(name="PostgreSQL", category="Backend", proficiency=90, years=7, display_order=4),
                Skill(name="Redis", category="Backend", proficiency=85, years=5, display_order=5),
                # Frontend
                Skill(name="Next.js / React", category="Frontend", proficiency=88, years=4, display_order=1),
                Skill(name="TypeScript", category="Frontend", proficiency=90, years=5, display_order=2),
                Skill(name="Tailwind CSS", category="Frontend", proficiency=85, years=3, display_order=3),
                # DevOps / Cloud
                Skill(name="Docker", category="DevOps", proficiency=90, years=5, display_order=1),
                Skill(name="AWS", category="DevOps", proficiency=82, years=4, display_order=2),
                Skill(name="CI/CD", category="DevOps", proficiency=85, years=5, display_order=3),
                # AI / Automation
                Skill(name="n8n / Workflow Automation", category="AI / Automation", proficiency=88, years=3, display_order=1),
                Skill(name="LLM Integration", category="AI / Automation", proficiency=80, years=2, display_order=2),
            ]
            db.add_all(skills)
            print("✓ Skills seeded")

        # Sample posts
        result = await db.execute(select(Post).limit(1))
        if not result.scalar_one_or_none():
            posts = [
                Post(
                    title="Designing Idempotent Webhooks that Survive Retries",
                    slug="idempotent-webhooks",
                    excerpt="Practical patterns for making webhook handlers safe under at-least-once delivery.",
                    content="""# Designing Idempotent Webhooks that Survive Retries

Most payment and SaaS platforms deliver webhooks with *at-least-once* semantics. Your handler will eventually see the same event twice.

## The core idea

Treat every webhook as a potential replay. Store a durable key (event id + type) and short-circuit if you have already processed it.

```python
async def handle_webhook(event_id: str, payload: dict):
    async with db.begin():
        existing = await db.get(ProcessedEvent, event_id)
        if existing:
            return {"status": "already_processed"}
        # ... business logic ...
        db.add(ProcessedEvent(id=event_id, processed_at=utcnow()))
```

## Extra safeguards

- Use database unique constraints, not just application checks.
- Make side-effects (emails, external APIs) also idempotent or gate them behind the same key.
- Log and monitor duplicate rates — spikes often signal platform retries or bugs on the sender side.

This pattern has saved me from double-charging customers more than once.
""",
                    tags=["Python", "FastAPI", "Reliability", "Webhooks"],
                    reading_time_minutes=4,
                    is_published=True,
                    published_at=datetime(2025, 9, 12, tzinfo=timezone.utc),
                ),
                Post(
                    title="When to Reach for Redis Streams vs. a Queue",
                    slug="redis-streams-vs-queues",
                    excerpt="A practical decision guide based on ordering, fan-out, and operational complexity.",
                    content="""# When to Reach for Redis Streams vs. a Queue

Redis Streams are excellent when you need:

- Append-only log semantics
- Consumer groups with acknowledgment
- The ability to re-read history

Classic queues (RQ, Celery + Rabbit/Redis list) win when you primarily care about fire-and-forget background jobs.

I default to Streams for event pipelines and to a simple queue for “send this email later”.
""",
                    tags=["Redis", "Architecture", "Backend"],
                    reading_time_minutes=3,
                    is_published=True,
                    published_at=datetime(2025, 11, 3, tzinfo=timezone.utc),
                ),
            ]
            db.add_all(posts)
            print("✓ Posts seeded")

        await db.commit()
        print("\n✅ Seed complete.")


if __name__ == "__main__":
    asyncio.run(seed())
