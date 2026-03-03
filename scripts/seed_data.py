# scripts/seed_data.py

import asyncio
import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.models.tenant import Tenant
from app.services.ingestion_service import IngestionService


SAMPLE_DOCUMENTS = [
    {
        "title": "Refund Policy Report",
        "description": "Analysis of refund trends in events.",
        "content": """
1 Introduction
This report analyzes refund trends across multiple events.

1.1 Background
Refunds increased significantly during outdoor events.

2 Causes of Refunds
Weather disruptions and crowd management issues were primary causes.

2.1 Weather Impact
Heavy rainfall led to event cancellations.

2.2 Crowd Control Issues
Overcrowding caused safety concerns leading to refunds.

3 Conclusion
Refunds were strongly correlated with outdoor conditions.
"""
    },
    {
        "title": "Event Operations Guide",
        "description": "Operational checklist for event management.",
        "content": """
1 Overview
This guide describes event preparation procedures.

1.1 Venue Preparation
Ensure safety checks and crowd management planning.

2 Logistics
Plan entry checkpoints and emergency exits.

3 Risk Management
Monitor weather forecasts and crowd density.
"""
    }
]


async def seed():
    async with AsyncSessionLocal() as db:

        # 1️⃣ Create tenant
        tenant = Tenant(
            id=uuid.uuid4(),
            name="Test Tenant"
        )

        db.add(tenant)
        await db.commit()
        await db.refresh(tenant)

        print(f"🏢 Created Tenant: {tenant.name}")
        print(f"Tenant ID: {tenant.id}")

        # 2️⃣ Ingest documents
        ingestion_service = IngestionService()

        for doc in SAMPLE_DOCUMENTS:
            print(f"📄 Seeding document: {doc['title']}")

            await ingestion_service.ingest_document(
                db=db,
                tenant_id=tenant.id,
                title=doc["title"],
                description=doc["description"],
                content=doc["content"]
            )

        print("✅ Seeding complete.")


if __name__ == "__main__":
    asyncio.run(seed())