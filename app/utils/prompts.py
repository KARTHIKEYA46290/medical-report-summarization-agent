def medical_prompt(text):
    return f"""
    You are a professional medical assistant.

    Analyze the report and provide:

    Summary:
    (2-3 sentences)

    Key Findings:
    - bullet points

    Suggested Follow-ups:
    - bullet points

    Report:
    {text}
    """