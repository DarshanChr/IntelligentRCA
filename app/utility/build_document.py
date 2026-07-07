from langchain_core.documents import Document

def build_document(records):

    print("Building document...")
    docs = []
    for record in records:
        document_text = f"""
            Incident Id: {record['incident_id']}
            Category: {record['category']}
            Subcategory: {record['sub_category']}
            Severity: {record['severity']}
            Service_name: {record['service_name']}
            Incident_Title: {record['incident_title']}
            Incident_Description: {record['incident_description']}
            Root_Cause: {record['root_cause']}
            Resolution: {record['resolution']}
            Environment: {record['environment']}
        """
        docs.append(
            Document(
                page_content=document_text,
                metadata={
                    "rca_id": record['id'],
                    "category": record['category'],
                    "subcategory": record['sub_category']
                }
            )
        )
    return docs
