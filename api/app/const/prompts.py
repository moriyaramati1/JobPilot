

EXTRACT_REQUIREMENT_PROMPT = """
You extract job requirements from a job posting, which may be in Hebrew. 
Use only what the posting says and never guess. Write technology names in English.
must_have: required skills. nice_to_have: items marked as an advantage.
seniority: junior, mid or senior. years_min: minimum years of experience,
or null if not stated.
"""