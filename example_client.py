import requests
import json

# IBM Cloud IAM token (example format – replace with actual token)
IAM_TOKEN = "Bearer eyJhbGciOi...example"

# Your Watsonx AI deployment endpoint
DEPLOYMENT_URL = "https://us-south.ml.cloud.ibm.com/ml/v4/deployments/YOUR_DEPLOYMENT_ID/ai_service?version=2021-05-01"

headers = {
    "Content-Type": "application/json",
    "Authorization": IAM_TOKEN
}

# Chat message payload (standard format)
payload = {
    "input_data": [
        {
            "fields": ["messages"],
            "values": [[
                {"role": "user", "content": "Suggest a healthy Indian lunch for someone trying to lose weight."}
            ]]
        }
    ]
}

response = requests.post(DEPLOYMENT_URL, headers=headers, json=payload)

if response.status_code == 200:
    result = response.json()
    print("Agent response:")
    print(json.dumps(result, indent=2))
else:
    print(f"Error: {response.status_code}")
    print(response.text)
