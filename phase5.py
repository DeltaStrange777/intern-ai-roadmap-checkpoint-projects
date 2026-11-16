from urllib import response

from openai import OpenAI
from dotenv import load_dotenv
import requests
import os
import json
import arcpy
from sympy import content

load_dotenv()

client = OpenAI(base_url="https://openrouter.ai/api/v1" ,api_key=os.getenv("OPENAI_API_KEY"))

def classify_feature(feature, client, model):

    prompt = f"""
    You are a GIS analyst.

    Classify in terms of its business or land use type 
    NOT geometry type (Point, Polyline or Polygon)

    Classify this GIS feature and provide a one-line summary.

    Return ONLY JSON.

    {{
        "classification": "...",
        "summary": "..."
    }}

    Feature:
    {feature}
    """
    response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
    )
    
    content = response.choices[0].message.content
    
    content = response.choices[0].message.content
    
    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()
    
    result = json.loads(content)
    
    return result


def classify_feature_ollama(feature):
    prompt = f"""
    You are a GIS analyst.

    Classify in terms of its business or land use type 
    NOT geometry type (Point, Polyline or Polygon)

    Classify this GIS feature and provide a one-line summary.

    Return ONLY JSON.

    {{
        "classification": "...",
        "summary": "..."
    }}

    Feature:
    {feature}
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral:latest",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()
    content = data['response']

    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    result = json.loads(content)

    print("\nMODEL: mistral:latest")
    print("-" * 40)
    print(json.dumps(result, indent=2))
    
    return result

fc=r"C:\Users\k.varghese\Desktop\APEW_17.0_Jan25_StudentData 1\APEW\Texas\Stores.gdb\Stores"

fields=["OBJECTID",
    "Ctr_Name",
    "Street",
    "City",
    "State",
    "Zip",
    "Parking",
    "Store_ID",
    "Lon",
    "Lat",
    "Employees",
    "Shape"]

with arcpy.da.SearchCursor(fc, fields) as cursor:
    for row in cursor:
        feature= {"objectid": row[0],
                  "ctr_name": row[1],
                  "street": row[2],
                  "city": row[3],
                  "state": row[4],
                  "zip": row[5],
                  "parking": row[6],
                  "store_id": row[7],
                  "lon": row[8],
                  "lat": row[9],
                  "employees": row[10],
                  "shape": row[11]
        }

        print("\nFEATURE ATTRIBUTES")
        print("-" * 50)
        print("{")

        for key, value in feature.items():
             print(f"    {key}: {value}")
        print("}")

        models = ["deepseek/deepseek-chat","qwen/qwen-2.5-72b-instruct"]
        mistral_result = classify_feature_ollama(feature)
        for model in models:
            result = classify_feature(feature, client, model)
            print(f"\nMODEL: {model}")
            print("-" * 50)
            print(json.dumps(result, indent=4))


import time
start = time.time()

# LLM call
end = time.time()
print(end - start)

