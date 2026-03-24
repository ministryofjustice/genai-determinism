# Testing Generative AI Determinism

Test whether GenAI model responses are deterministic when called repeatedly with the same prompt and settings.

Uses **Amazon Bedrock** (Claude) to send the same prompt multiple times and compares outputs.

## Setup

1. **Install dependencies** (requires Python 3.14+ and [uv](https://docs.astral.sh/uv/)):

   ```sh
   uv sync
   ```

2. **Authenticate with AWS**

**Vault**: `aws-vault exec [sandbox profile]`

Or export your temporary AWS Keys from your sandbox account into the terminal

## Usage

Run the script:

```sh
uv run main.py
```

It sends the same prompt to the model multiple times and reports whether all responses were identical.

## Configuration

Edit the constants at the top of [main.py](main.py) to adjust behaviour:

| Setting       | Default                          | Description                              |
|---------------|----------------------------------|------------------------------------------|
| `MODEL_ID`    | `anthropic.claude-opus-4-6-v1` | Bedrock model identifier                 |
| `USER_PROMPT` | `"Give me 3 facts about the moon."` | Prompt sent to the model             |
| `RUNS`        | `5`                              | Number of repeated calls                 |
| `TEMPERATURE` | `0.0`                           | Lower = more deterministic               |
| `TOP_K`       | `1`                              | `1` = always pick the top token          |
| `MAX_TOKENS`  | `200`                            | Max output length                        |
