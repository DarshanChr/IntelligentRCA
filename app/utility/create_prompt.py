

def create_prompt(request, context):
    prompt = f"""
    You are an intelligent RCA assistant.

    Current Incident:
    Category: {request.category}
    Subcategory: {request.subcategory}

    Incident Description:
    {request.description}

    Historical Similar RCAs:
    {context}

    Instructions:
    1. Analyze the current incident.
    2. Use historical RCAs as reference.
    3. Generate the most probable root cause.
    4. Provide recommended actions.
    5. Mention confidence score between 0 and 100.

    Response Format:

    Probable RCA:
    ...

    Recommended Actions:
    - ...
    - ...

    Confidence Score:
    ...
    """

    return prompt