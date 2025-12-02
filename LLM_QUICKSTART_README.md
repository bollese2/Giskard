# LLM Quickstart Setup Instructions

## Prerequisites

You need:
1. Python 3.11 environment (already set up with conda)
2. OpenAI API key

## Step 1: Install Dependencies

Run this command to install all required packages:

```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard pip install langchain langchain-community langchain-openai pypdf faiss-cpu openai tiktoken
```

## Step 2: Set OpenAI API Key

Get your API key from: https://platform.openai.com/api-keys

Then set it as an environment variable:

```powershell
# For current session only
$env:OPENAI_API_KEY = "sk-your-api-key-here"

# Or permanently (requires restart)
[System.Environment]::SetEnvironmentVariable('OPENAI_API_KEY', 'sk-your-api-key-here', 'User')
```

## Step 3: Run the Quickstart

```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard python llm_quickstart.py
```

## What the Script Does

1. **Builds a RAG Model**: Downloads the IPCC Climate Change Report (362 pages) and creates a vector database
2. **Tests the Model**: Asks sample questions about climate change
3. **Wraps with Giskard**: Prepares the model for vulnerability scanning
4. **Runs Hallucination Scan**: Detects issues like sycophantic behavior
5. **Optional Full Scan**: Tests all vulnerability categories (takes 20-30 min)
6. **Generates Reports**: Creates HTML reports you can view in your browser

## Expected Costs

- **Hallucination scan only**: ~$0.40 in OpenAI API credits
- **Full scan**: ~$2-5 in OpenAI API credits (uses GPT-4 for evaluation)

## Output Files

- `scan_report_hallucination.html` - Hallucination scan results
- `scan_report_full.html` - Full scan results (if you run it)

## Troubleshooting

### Missing Dependencies
If you get import errors, run:
```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard pip install "giskard[llm]" langchain langchain-community langchain-openai pypdf faiss-cpu openai tiktoken
```

### OpenAI API Key Error
Make sure your API key is set:
```powershell
echo $env:OPENAI_API_KEY
```

### Slow Loading
The IPCC report is large (362 pages). The first load takes 3-5 minutes to:
- Download the PDF
- Split into chunks
- Create embeddings
- Build vector index

This is normal and only happens once per run.

## Alternative: Run in Jupyter Notebook

If you prefer an interactive notebook:

```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard jupyter notebook docs/getting_started/quickstart/quickstart_llm.ipynb
```
