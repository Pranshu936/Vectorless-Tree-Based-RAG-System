# app/services/ingestion_service.py

import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.document import Document
from app.ingestion.cleaner import DocumentCleaner
from app.ingestion.parser import DocumentParser
from app.ingestion.metadata_extractor import MetadataExtractor
from app.tree_index.tree_builder import TreeBuilder
from app.security.access_control import AccessControl


class IngestionService:
    """
    Orchestrates full document ingestion pipeline.
    """

    def __init__(self):
        self.cleaner = DocumentCleaner()
        self.parser = DocumentParser()
        self.metadata_extractor = MetadataExtractor()
        self.tree_builder = TreeBuilder()
        self.access_control = AccessControl()

    async def ingest_document(
        self,
        db: AsyncSession,
        tenant_id,
        title: str,
        description: str,
        content: str
    ) -> Document:

        
        await self.access_control.validate_tenant_exists(db, tenant_id)

        
        cleaned_content = self.cleaner.clean(content)

        
        metadata = self.metadata_extractor.extract(cleaned_content)

       
        document = Document(
            id=uuid.uuid4(),
            tenant_id=tenant_id,
            title=title,
            description=description,
            content=cleaned_content,
        )

        db.add(document)
        await db.commit()
        await db.refresh(document)

       
        sections = self.parser.parse(cleaned_content)

    
        await self.tree_builder.build_and_store(
            db=db,
            document_id=document.id,
            sections=sections
        )

        return document