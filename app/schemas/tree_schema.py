# app/schemas/tree_schema.py

from pydantic import BaseModel, UUID4
from typing import List, Optional


# =====================================
# Tree Node Representation
# =====================================

class TreeNodeSchema(BaseModel):
    id: UUID4
    title: str
    level: int
    order_index: int
    children: Optional[List["TreeNodeSchema"]] = None

    class Config:
        from_attributes = True


# Needed for recursive models
TreeNodeSchema.model_rebuild()


# =====================================
# Tree Navigation Selection Output
# =====================================

class TreeSelectionResponse(BaseModel):
    selected_node_ids: List[UUID4]
    reasoning: Optional[str] = None