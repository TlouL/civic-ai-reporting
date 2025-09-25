import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv('OPENAI_API_KEY')

async def analyze_report(title: str, description: str):
    prompt = f'''
A citizen submitted a civic issue report:
Title: {title}
Description: {description}

Categorize the issue (choose one: Road, Water, Electricity, Safety, Waste, Other).
Then provide a 2-3 sentence analysis and a priority level (Low / Medium / High).
Return only JSON (single object) with keys: category, analysis, priority.
'''
    response = openai.ChatCompletion.create(
        model='gpt-4o-mini',
        messages=[{'role': 'user', 'content': prompt}],
        temperature=0.2
    )
    return response['choices'][0]['message']['content']
