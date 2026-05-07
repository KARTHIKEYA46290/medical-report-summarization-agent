def parse_entities(text):
    sections = {
        "symptoms": [],
        "diagnosis": [],
        "treatment": []
    }

    current = None

    for line in text.split("\n"):
        line = line.strip()

        if line.lower().startswith("symptoms"):
            current = "symptoms"
        elif line.lower().startswith("diagnosis"):
            current = "diagnosis"
        elif line.lower().startswith("treatment"):
            current = "treatment"
        elif line.startswith("-") and current:
            sections[current].append(line[1:].strip())

    return sections
def parse_output(text):
    result = {
        "summary": "",
        "findings": [],
        "followups": []
    }

    # Normalize text
    text = text.replace("\n", " ")

    # ---- SUMMARY ----
    if "Summary:" in text:
        result["summary"] = text.split("Summary:")[1].split("Key Findings:")[0].strip()

    # ---- FINDINGS ----
    if "Key Findings:" in text:
        findings_part = text.split("Key Findings:")[1].split("Suggested Follow-ups:")[0]

        findings = findings_part.split("-")
        result["findings"] = [f.strip() for f in findings if f.strip()]

    # ---- FOLLOWUPS ----
    if "Suggested Follow-ups:" in text:
        followups_part = text.split("Suggested Follow-ups:")[1]

        followups = followups_part.split("-")
        result["followups"] = [f.strip() for f in followups if f.strip()]

    return result