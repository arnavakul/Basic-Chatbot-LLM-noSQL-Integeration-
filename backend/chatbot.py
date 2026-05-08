from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

def generate_query(user_message):

    prompt = f"""
    You are a MongoDB query assistant.

    Collection Name:
    employees

    Fields:
    - name (string)
    - email (string)
    - age (integer)
    - hobbies (array of strings)

    Rules:
    - Return ONLY valid JSON
    - No explanation
    - No markdown
    - No extra text

    Examples:

    User: Show employees above age 25
    Output:
    {{"age": {{"$gt": 25}}}}

    User: Show employee named Arnav
    Output:
    {{"name": "Arnav"}}

    User: Show employees who like cricket
    Output:
    {{"hobbies": "cricket"}}

    User Question:
    {user_message}
    """

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        response_text = response.choices[0].message.content

        if response_text is None:
            return {}

        # Clean markdown
        response_text = response_text.replace("```json", "")
        response_text = response_text.replace("```", "")
        response_text = response_text.strip()

        print("AI RESPONSE:")
        print(response_text)

        query = json.loads(response_text)

        return query

    except Exception as e:

        print("ERROR IN AI QUERY GENERATION:")
        print(str(e))

        return {}    
    prompt =  f"""
    
    You are a MongoDB query assistant.
    Collection Name:
    employees
    
    Fields:
    - name (string)
    - email (string)
    - age (integer)
    - hobbies (string)
    
    Rules:
    
    - Return ONLY a MongoDB filter query
    - Return valid JSON only
    - Do not explain anything
    - Do not add markdown
    - Do not add ```json
    
    Examples:
    
    User: Show employees above age 25
    Output:
    {{"age": {{"$gt": 25}}}}

    User: Show employees in AI department
    Output:
    {{"department": "AI"}}

    User: Show employees with salary above 50000
    Output:
    {{"salary": {{"$gt": 50000}}}}
    
    User Question:
    {user_message}
    
    """
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role":"user",
                "content": prompt
            }
        ],
        temperature= 0 
    )
    
    response_text = response.choices[0].message.content

    if response_text is None:   
        return {}

    query = json.loads(response_text)
    
    return query
    