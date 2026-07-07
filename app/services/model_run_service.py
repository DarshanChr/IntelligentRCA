from sqlalchemy.orm import Session
from app.db.rca_repository import get_unprocessed_records, mark_processed_records
from app.models.rca_suggestion import RCASuggestionRequest, RCASuggestionResponse
from app.services.chunking_service import chunk
from app.services.embedding_service import get_embedding_model
from app.services.vectore_store_service import store_to_vector_db, fetch_records
from app.utility.build_document import build_document



class RunModel:

    def __init__(self, db: Session):
        self.db = db

    def run_model(self, batch_size: int):

        #fetch all un processed records
        print("Inside Running model")

        batch_number = 1

        while True:
            print(f"Starting Batch {batch_number}")

            records = get_unprocessed_records(self.db, batch_size)

            if not records:
                print("No more records to process.")
                break

            print(
                f"Batch {batch_number}: "
                f"Fetched {len(records)} records"
            )

            # Create LangChain Documents
            docs = build_document(records)

            # chunks
            chunks = chunk(docs)

            print(
                f"Batch {batch_number}: "
                f"Generated {len(chunks)} chunks"
            )

            # Generate embeddings
            embedding_model = get_embedding_model()

            # store into vector db
            vector_store = store_to_vector_db(embedding_model)

            print("Storing vectors to vector database")
            vector_store.add_documents(chunks)

            print(
                f"Batch {batch_number}: "
                f"Successfully processed"
            )

            batch_number += 1

            print(f"Insert {batch_size} tracker records")
            mark_processed_records(self.db,records)


        return { "status": "SUCCESS"}


    def get_suggestion(self,request: RCASuggestionRequest):
        print("Inside Getting suggestion")
        print(f"user provided details: {request.category} -> {request.subcategory} -> {request.description}")

        # fetch details from chroma
        result = fetch_records(get_embedding_model(), request)

        print("returning result...")
        return result







