from sqlalchemy.orm import Session
from sqlalchemy import text


def get_unprocessed_records(
        db: Session,
        batch_size: int,
):

    query = text("""
    SELECT r.*
        FROM RCA_TABLE r
        LEFT JOIN RAG_INGESTION_TRACKER t
            ON r.id = t.rca_id
        WHERE t.rca_id IS NULL
        ORDER BY r.id
        LIMIT :batch_size
    """)

    results = db.execute(query, {"batch_size": batch_size})
    return results.mappings().all()

def mark_processed_records(
        db: Session,
        records
):
    query = text("""
                 INSERT INTO RAG_INGESTION_TRACKER(rca_id,
                                                   source_updated_at,
                                                   embedded_at,
                                                   embedding_model,
                                                   embedding_version,
                                                   status)
                 VALUES (:rca_id,
                         :source_updated_at,
                         CURRENT_TIMESTAMP,
                         :embedding_model,
                         :embedding_version,
                         'COMPLETED')
                 """)

    data = []
    for record in records:
        data.append({
            "rca_id": record["id"],
            "source_updated_at": record["updated_at"],
            "embedding_model": "all-MiniLM-L6-v2",
            "embedding_version": "v1"
        })

    db.execute(query, data)
    db.commit()


class RCARepository:
    pass



