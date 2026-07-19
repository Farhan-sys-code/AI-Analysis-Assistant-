import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv('Grok_API_Key')

client = Groq(api_key = api_key)

def create_prompt(summary):
    prompt = f"""
You are a professional Data Scientist with 10 years of industry experience.

Here is a dataset summary:
    "shape" : {summary['shape']},
    "max_sales" : {summary['max_sales']},
    "min_sales" : {summary['min_sales']},
    "total_records":{summary['total_records']}
    "avg_sales" : {summary['avg_sales']},
    "avg_quantity" : {summary['avg_quantity']},
    "Top_sales_category" : {summary['Top_sales_category']},


Write a 3-4 sentence business insight based on this data. Your explanation must:
1. Mention what the numbers actually MEAN for the business (not just repeat them)
2. Compare values where relevant (e.g., how does max compare to average?)
3. Give one actionable recommendation based on the top category
4. Avoid generic phrases like "the data shows" — be specific and insightful
"""
    return prompt

def get_ai_explanation(summary):
    try:
        prompt = create_prompt(summary)
        response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
        )
        explanation = response.choices[0].message.content
        return explanation
    except Exception as e:
        print("Real Error",e)
        return "Currently network is not available"
        
        


