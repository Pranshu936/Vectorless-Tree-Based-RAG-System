# app/retrieval/postgres_search.py

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from typing import List, Dict, Optional
from app.core.exceptions import RetrievalException


class PostgresSearch:
    """
    PostgreSQL Full-Text Search wrapper.
    Uses Neon-compatible FTS queries.
    """

    async def search(
        self,
        db: AsyncSession,
        tenant_id,
        query: str,
        node_ids: Optional[List[str]] = None,
        top_k: int = 5,
    ) -> List[Dict]:
        """
        Performs FTS search inside tree_nodes table.

        Filters:
        - tenant isolation
        - selected node IDs (from tree navigation)
        """

        try:
            sql = """
                SELECT
                    tn.id,
                    tn.title,
                    tn.content,
                    ts_rank(
                        to_tsvector('english', tn.content),
                        plainto_tsquery('english', :query)
                    ) AS rank
                FROM tree_nodes tn
                JOIN documents d ON tn.document_id = d.id
                WHERE d.tenant_id = :tenant_id
                  AND to_tsvector('english', tn.content)
                      @@ plainto_tsquery('english', :query)
            """

            params = {
                "tenant_id": str(tenant_id),
                "query": query,
            }

            # Optional node filtering (from tree navigation)
            if node_ids:
                sql += " AND tn.id = ANY(:node_ids)"
                params["node_ids"] = node_ids

            sql += """
                ORDER BY rank DESC
                LIMIT :top_k
            """

            params["top_k"] = top_k

            result = await db.execute(text(sql), params)
            rows = result.mappings().all()

            return [
                {
                    "id": row["id"],
                    "title": row["title"],
                    "content": row["content"],
                    "rank": float(row["rank"]),
                }
                for row in rows
            ]

        except Exception as e:
            raise RetrievalException(
                details=f"Postgres FTS search failed: {str(e)}"
            )