# app/api/document_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.document_schema import (
    DocumentCreate,
    DocumentResponse
)
from app.models.document import Document
from app.ingestion.cleaner import DocumentCleaner
from app.ingestion.parser import DocumentParser
from app.ingestion.metadata_extractor import MetadataExtractor
from app.tree_index.tree_builder import TreeBuilder
from app.security.access_control import AccessControl
from app.security.input_validator import InputValidator

import uuid


router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/", response_model=DocumentResponse)
async def create_document(
    payload: DocumentCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    Upload and index a new document.
    """

    # Validate tenant exists
    access_control = AccessControl()
    await access_control.validate_tenant_exists(db, payload.tenant_id)

    # Clean content
    cleaner = DocumentCleaner()
    cleaned_content = cleaner.clean(payload.content)

    # Extract metadata (optional future storage)
    metadata_extractor = MetadataExtractor()
    metadata = metadata_extractor.extract(cleaned_content)

    # Save document
    document = Document(
        id=uuid.uuid4(),
        tenant_id=payload.tenant_id,
        title=payload.title,
        description=payload.description,
        content=cleaned_content,
    )

    db.add(document)
    await db.commit()
    await db.refresh(document)

    # Parse document into sections
    parser = DocumentParser()
    sections = parser.parse(cleaned_content)

    # Build tree nodes
    tree_builder = TreeBuilder()
    await tree_builder.build_and_store(
        db=db,
        document_id=document.id,
        sections=sections
    )

    return document