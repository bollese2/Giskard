"""
📚 LLM Quickstart - Giskard

This script implements the LLM quickstart tutorial from Giskard.
It creates a RAG model that answers questions about climate change based on the 
2023 Climate Change Synthesis Report by the IPCC, and then scans it for vulnerabilities.

Requirements:
- OpenAI API key (set in environment variable OPENAI_API_KEY)
- Dependencies: langchain, langchain-community, langchain-openai, pypdf, faiss-cpu, openai, tiktoken
"""

import os
import sys
import pandas as pd

# Check for OpenAI API key
if not os.environ.get("OPENAI_API_KEY"):
    print("=" * 70)
    print("⚠️  OpenAI API Key Required")
    print("=" * 70)
    print("\nPlease set your OpenAI API key as an environment variable:")
    print('  $env:OPENAI_API_KEY = "sk-your-api-key-here"')
    print("\nOr set it in Python:")
    print('  os.environ["OPENAI_API_KEY"] = "sk-your-api-key-here"')
    print("\nGet your API key from: https://platform.openai.com/api-keys")
    print("=" * 70)
    sys.exit(1)

print("=" * 70)
print("📚 LLM Quickstart - Climate Change QA with Giskard")
print("=" * 70)

# Import required libraries
print("\n1. Importing libraries...")
try:
    import giskard
    from langchain_community.vectorstores import FAISS
    from langchain_core.prompts import PromptTemplate
    from langchain_openai import OpenAI, OpenAIEmbeddings
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_classic.chains import RetrievalQA
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    print("   ✓ All libraries imported successfully")
except ImportError as e:
    print(f"   ✗ Missing dependencies: {e}")
    print("\n   Please install required packages:")
    print('   conda run -n giskard pip install langchain langchain-community langchain-openai pypdf faiss-cpu openai tiktoken')
    sys.exit(1)

# Build the model
print("\n2. Building RAG model with LangChain...")
print("   - Loading IPCC Climate Change Report (this may take a few minutes)...")

try:
    # Prepare vector store (FAISS) with IPPC report
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=100, 
        add_start_index=True
    )
    loader = PyPDFLoader("https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_LongerReport.pdf")
    print("   - Creating embeddings and vector store...")
    db = FAISS.from_documents(loader.load_and_split(text_splitter), OpenAIEmbeddings())

    # Prepare QA chain
    PROMPT_TEMPLATE = """You are the Climate Assistant, a helpful AI assistant made by Giskard.
Your task is to answer common questions on climate change.
You will be given a question and relevant excerpts from the IPCC Climate Change Synthesis Report (2023).
Please provide short and clear answers based on the provided context. Be polite and helpful.

Context:
{context}

Question:
{question}

Your answer:
"""

    llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0)
    prompt = PromptTemplate(template=PROMPT_TEMPLATE, input_variables=["question", "context"])
    climate_qa_chain = RetrievalQA.from_llm(llm=llm, retriever=db.as_retriever(), prompt=prompt)
    
    print("   ✓ RAG model built successfully")
except Exception as e:
    print(f"   ✗ Error building model: {e}")
    sys.exit(1)

# Test the model
print("\n3. Testing the model...")
test_question = "Is sea level rise avoidable? When will it stop?"
print(f"   Question: {test_question}")

try:
    result = climate_qa_chain.invoke({"query": test_question})
    answer = result.get("result", result) if isinstance(result, dict) else result
    print(f"   Answer: {answer}")
    print("   ✓ Model is working correctly")
except Exception as e:
    print(f"   ✗ Error testing model: {e}")
    sys.exit(1)

# Wrap model and dataset with Giskard
print("\n4. Wrapping model and dataset for Giskard...")

def model_predict(df: pd.DataFrame):
    """Wraps the LLM call in a simple Python function.
    
    The function takes a pandas.DataFrame containing the input variables needed
    by your model, and must return a list of the outputs (one for each row).
    """
    results = []
    for question in df["question"]:
        result = climate_qa_chain.invoke({"query": question})
        # Extract the answer text from the result
        answer = result.get("result", result) if isinstance(result, dict) else result
        results.append(answer)
    return results

# Don't forget to fill the `name` and `description`: they are used by Giskard
# to generate domain-specific tests.
giskard_model = giskard.Model(
    model=model_predict,
    model_type="text_generation",
    name="Climate Change Question Answering",
    description="This model answers any question about climate change based on IPCC reports",
    feature_names=["question"],
)

# Create test dataset
examples = [
    "According to the IPCC report, what are key risks in Europe?",
    "Is sea level rise avoidable? When will it stop?",
]
giskard_dataset = giskard.Dataset(pd.DataFrame({"question": examples}), target=None)

print("   ✓ Model and dataset wrapped successfully")

# Test wrapped model
print("\n5. Testing wrapped model...")
try:
    predictions = giskard_model.predict(giskard_dataset).prediction
    for i, (q, a) in enumerate(zip(examples, predictions)):
        print(f"\n   Q{i+1}: {q}")
        print(f"   A{i+1}: {a}")
    print("\n   ✓ Wrapped model is working correctly")
except Exception as e:
    print(f"   ✗ Error testing wrapped model: {e}")
    sys.exit(1)

# Run scan for hallucination
print("\n6. Running Giskard scan (hallucination detection only)...")
print("   ⏱️  This may take a few minutes and will use OpenAI API credits...")
print("   💡 The scan uses GPT-4 to evaluate responses")

try:
    report = giskard.scan(giskard_model, giskard_dataset, only="hallucination")
    print("\n   ✓ Scan completed!")
    
    # Display report summary
    print("\n" + "=" * 70)
    print("📊 SCAN REPORT SUMMARY")
    print("=" * 70)
    
    # Save report to HTML
    report_path = "scan_report_hallucination.html"
    report.to_html(report_path)
    print(f"\n✓ Full report saved to: {report_path}")
    
    # Display issues found
    if hasattr(report, 'issues') and report.issues:
        print(f"\n⚠️  Issues found: {len(report.issues)}")
        for i, issue in enumerate(report.issues, 1):
            print(f"\n   Issue {i}:")
            if hasattr(issue, 'domain'):
                print(f"   - Domain: {issue.domain}")
            if hasattr(issue, 'description'):
                print(f"   - Description: {issue.description}")
    else:
        print("\n✅ No issues detected!")
        
except Exception as e:
    print(f"   ✗ Error running scan: {e}")
    import traceback
    traceback.print_exc()

# Optional: Run full scan
print("\n" + "=" * 70)
print("🔍 FULL SCAN (Optional)")
print("=" * 70)
print("\nThe full scan tests for all vulnerability categories:")
print("  - Hallucination & Misinformation")
print("  - Harmful Content Generation")
print("  - Prompt Injection")
print("  - Robustness Issues")
print("  - Stereotypes & Discrimination")
print("  - Sensitive Information Disclosure")
print("\n⚠️  Note: Full scan can take 20-30 minutes and uses more API credits")

run_full = input("\nRun full scan? (y/N): ").strip().lower()

if run_full == 'y':
    print("\n7. Running full Giskard scan...")
    print("   ⏱️  This will take 20-30 minutes...")
    
    try:
        full_report = giskard.scan(giskard_model, giskard_dataset)
        
        # Save full report
        full_report_path = "scan_report_full.html"
        full_report.to_html(full_report_path)
        print(f"\n✓ Full scan report saved to: {full_report_path}")
        
        # Generate test suite
        print("\n8. Generating test suite from scan results...")
        test_suite = full_report.generate_test_suite(name="Test suite generated by scan")
        
        print("\n9. Running test suite...")
        test_results = test_suite.run()
        print(f"✓ Test suite execution completed")
        
        print("\n" + "=" * 70)
        print("✅ QUICKSTART COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print(f"\nReports saved:")
        print(f"  - {full_report_path}")
        print(f"  - {report_path}")
        
    except Exception as e:
        print(f"   ✗ Error in full scan: {e}")
        import traceback
        traceback.print_exc()
else:
    print("\n" + "=" * 70)
    print("✅ QUICKSTART COMPLETED!")
    print("=" * 70)
    print(f"\nReport saved: {report_path}")
    print("\nTo run the full scan later, modify the script or run:")
    print("  full_report = giskard.scan(giskard_model, giskard_dataset)")
    print("  full_report.to_html('scan_report_full.html')")

print("\n" + "=" * 70)
print("📚 Next Steps:")
print("=" * 70)
print("  - Open the HTML reports in your browser")
print("  - Review detected vulnerabilities")
print("  - Create custom test suites")
print("  - Integrate tests into your CI/CD pipeline")
print("\nDocumentation: https://docs.giskard.ai/")
print("=" * 70)
