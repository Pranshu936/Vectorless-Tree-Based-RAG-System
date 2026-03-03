# scripts/create_tables.py

import asyncio

from app.core.database import engine, Base
from app.models import document, tree_node, tenant, query_log


async def create_tables():
    """
    Creates all database tables defined in models.
    """

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("✅ All tables created successfully.")


if __name__ == "__main__":
    asyncio.run(create_tables())