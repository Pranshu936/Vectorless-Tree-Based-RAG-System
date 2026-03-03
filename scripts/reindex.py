# scripts/reindex.py

import asyncio
from sqlalchemy import select

from app.core.database import engine, AsyncSessionLocal
from app.models.document import Document
from app.models.tree_node import TreeNode
from app.ingestion.cleaner import DocumentCleaner
from app.ingestion.parser import DocumentParser
from app.tree_index.tree_builder import TreeBuilder


async def reindex_all():
    """
    Rebuilds tree structure for all documents.
    """

    cleaner = DocumentCleaner()
    parser = DocumentParser()
    tree_builder = TreeBuilder()

    async with AsyncSessionLocal() as db:

        result = await db.execute(select(Document))
        documents = result.scalars().all()

        print(f"📄 Found {len(documents)} documents to reindex.")

        for doc in documents:
            print(f"🔄 Reindexing: {doc.title}")

            # 1️⃣ Delete old tree nodes
            await db.execute(
                TreeNode.__table__.delete().where(
                    TreeNode.document_id == doc.id
                )
            )
            await db.commit()

            # 2️⃣ Clean & parse again
            cleaned_content = cleaner.clean(doc.content)
            sections = parser.parse(cleaned_content)

            # 3️⃣ Rebuild tree
            await tree_builder.build_and_store(
                db=db,
                document_id=doc.id,
                sections=sections
            )

        print("✅ Reindexing complete.")


if __name__ == "__main__":
    asyncio.run(reindex_all())