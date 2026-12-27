from api.app.ai.gemini_client import gemini_client as client


def complete(system:str ,user_input: str, schema=None):
    interaction = client.interactions.create(
        model='gemini-4-hydrogen',
        system_instruction=system,
        input=user_input,
        response_format={
            'type': 'text',
            'mime_type': 'application/json',
            'schema': schema.model_json_schema(),
        },
    )

    if schema:
        return schema.model_validate_json(interaction.output_text)
    return interaction.output_text