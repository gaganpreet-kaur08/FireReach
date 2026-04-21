import os
import json
from pydantic import BaseModel
from typing import Type, TypeVar
from groq import AsyncGroq

T = TypeVar('T', bound=BaseModel)

async def generate_structured_response(prompt: str, response_schema: Type[T], model: str = 'llama-3.3-70b-versatile') -> T:
    """
    Calls the Groq API utilizing LLaMA 3 and JSON mode.
    Outputs are constrained to match the given Pydantic schema.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment.")
        
    client = AsyncGroq(api_key=api_key)
    
    # We must explicitly tell LLaMA to output JSON and provide the schema in the prompt
    schema_json = json.dumps(response_schema.model_json_schema(), indent=2)
    
    system_prompt = f"""You are a helpful assistant that outputs JSON only.
You must perfectly adhere to the following JSON schema:
{schema_json}
Return ONLY valid JSON. No markdown formatting, no explanations, no preamble.
"""
    
    response = await client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        temperature=0.7
    )
    
    response_text = response.choices[0].message.content
    
    # Parse the returned JSON text into the Pydantic model
    try:
        return response_schema.model_validate_json(response_text)
    except json.JSONDecodeError as e:
        print(f"Failed to parse LLM output: {response_text}")
        raise ValueError(f"LLM returned invalid JSON: {e}")
