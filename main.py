import json
import boto3

# Settings
REGION = "eu-west-2"
MODEL_ID = "anthropic.claude-opus-4-6-v1"


USER_PROMPT = "What is the meaning of life?"

# Limit output length
MAX_TOKENS = 500

# TEMPERATURE: 0.0 to 1.0.
# Controls randomness directly.
# Lower = more predictable, higher = more varied.
TEMPERATURE = 0.0

# TOP_K: Integer from 0 to 500
# The model keeps only the K most likely next tokens, then samples from those.
# Lower values = more restricted / more deterministic.
# Higher values = more variety.
# TOP_K = 1 is effectively "always take the top token".    
TOP_K = 1 


RUNS = 5 # Number of times to run the same prompt to test for determinism


bedrock = boto3.client("bedrock-runtime", region_name=REGION)


# Request body
body = {
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": MAX_TOKENS,
    "messages": [
        {
            "role": "user",
            "content": USER_PROMPT,
        }
    ],
    "temperature": TEMPERATURE,
    "top_k": TOP_K,
}


# Run repeated calls
outputs = []

for i in range(RUNS):
    response = bedrock.invoke_model(
        modelId=MODEL_ID,
        body=json.dumps(body),
    )

    result = json.loads(response["body"].read())
    text = result["content"][0]["text"].strip()
    outputs.append(text)

    print(f"Run {i+1}\n: {text}")
    print("----\n")



# Summary
unique_outputs = len(set(outputs))
print(f"Unique outputs: {unique_outputs}/{RUNS}")
print("All outputs deterministic across runs" if unique_outputs == 1 else "Not deterministic across runs")