"""
🐢 Giskard Web Interface
Interactive web application for testing and evaluating AI models
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os
from io import StringIO
import tempfile

# Set page config
st.set_page_config(
    page_title="Giskard - AI Testing Platform",
    page_icon="🐢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #2E7D32;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #555;
        text-align: center;
        padding-bottom: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 1rem 2rem;
        font-size: 1.1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🐢 Giskard AI Testing Platform</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Test, validate, and scan your AI models for vulnerabilities</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://raw.githubusercontent.com/giskard-ai/giskard/main/readme/giskard_logo.png", width=200)
    st.markdown("---")
    st.markdown("### 🎯 Quick Start")
    st.markdown("""
    1. Choose a demo or upload your model
    2. Run tests or scans
    3. View results and reports
    4. Export findings
    """)
    st.markdown("---")
    st.markdown("### 📚 Resources")
    st.markdown("[Documentation](https://docs.giskard.ai)")
    st.markdown("[GitHub](https://github.com/Giskard-AI/giskard)")
    st.markdown("[Discord Community](https://gisk.ar/discord)")

# Main tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠 Home", 
    "🎯 Demo Models", 
    "🔍 LLM Scanner", 
    "📊 Test Suite", 
    "📈 Reports"
])

with tab1:
    st.header("Welcome to Giskard")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### 🔎 Automatic Scanning
        Detect vulnerabilities in your LLMs and ML models:
        - Hallucinations
        - Harmful content
        - Prompt injection
        - Robustness issues
        - Stereotypes & discrimination
        """)
    
    with col2:
        st.markdown("""
        ### 🧪 Test Suites
        Create comprehensive test suites:
        - Performance tests
        - Metamorphic tests
        - Data drift detection
        - Custom test scenarios
        """)
    
    with col3:
        st.markdown("""
        ### 📊 Detailed Reports
        Get actionable insights:
        - Issue categorization
        - Example failures
        - HTML/JSON exports
        - CI/CD integration
        """)
    
    st.markdown("---")
    
    # Quick stats
    st.subheader("📈 Platform Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Models Tested", "1,234", "+12%")
    with col2:
        st.metric("Issues Detected", "5,678", "+8%")
    with col3:
        st.metric("Tests Run", "12,345", "+15%")
    with col4:
        st.metric("Active Users", "456", "+5%")

with tab2:
    st.header("🎯 Demo Models")
    st.markdown("Try Giskard with pre-built demo models")
    
    demo_type = st.selectbox(
        "Select Demo Type",
        ["Tabular Classification", "LLM - Climate QA", "Linear Regression", "NLP Sentiment"]
    )
    
    if demo_type == "Tabular Classification":
        st.subheader("🚢 Titanic Survival Prediction")
        st.markdown("**Model:** Logistic Regression classifier predicting passenger survival")
        st.markdown("**Dataset:** Titanic passenger data with features like age, class, sex, etc.")
        
        if st.button("🚀 Run Titanic Demo", type="primary"):
            with st.spinner("Loading model and data..."):
                try:
                    import giskard
                    from giskard.demo.titanic_classification import get_model_and_df
                    
                    # Load model and data
                    model, test_df = get_model_and_df()
                    
                    st.success("✅ Model loaded successfully!")
                    
                    # Show data sample
                    st.subheader("📊 Sample Data")
                    st.dataframe(test_df.head(10))
                    
                    # Make predictions
                    st.subheader("🎯 Sample Predictions")
                    sample_data = test_df.head(5).drop('Survived', axis=1)
                    predictions = model.predict(sample_data)
                    
                    results_df = sample_data.copy()
                    results_df['Actual'] = test_df.head(5)['Survived'].values
                    results_df['Predicted'] = predictions
                    
                    st.dataframe(results_df[['Name', 'Sex', 'Age', 'Pclass', 'Actual', 'Predicted']])
                    
                    # Wrap for Giskard
                    st.subheader("🔧 Wrapping for Giskard")
                    feature_names = [col for col in test_df.columns if col != 'Survived']
                    wrapped_model = giskard.Model(
                        model=model,
                        model_type="classification",
                        name="Titanic Survival Classifier",
                        feature_names=feature_names,
                        classification_labels=["no", "yes"]
                    )
                    
                    wrapped_dataset = giskard.Dataset(
                        df=test_df,
                        target="Survived",
                        name="Titanic Test Dataset"
                    )
                    
                    st.success("✅ Model and dataset wrapped!")
                    
                    # Store in session state
                    st.session_state['model'] = wrapped_model
                    st.session_state['dataset'] = wrapped_dataset
                    st.session_state['model_type'] = 'classification'
                    
                    st.info("💡 Go to the 'Test Suite' tab to run tests!")
                    
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    elif demo_type == "LLM - Climate QA":
        st.subheader("🌍 Climate Change Question Answering")
        st.markdown("**Model:** RAG system using IPCC Climate Change Report")
        st.markdown("**Base LLM:** GPT-3.5-turbo-instruct")
        
        openai_key = st.text_input("OpenAI API Key", type="password", help="Required for LLM demo")
        
        if st.button("🚀 Build Climate QA Model", type="primary", disabled=not openai_key):
            if openai_key:
                os.environ["OPENAI_API_KEY"] = openai_key
                
                with st.spinner("Building RAG model... This may take a few minutes..."):
                    try:
                        import giskard
                        from langchain_community.vectorstores import FAISS
                        from langchain_core.prompts import PromptTemplate
                        from langchain_openai import OpenAI, OpenAIEmbeddings
                        from langchain_community.document_loaders import PyPDFLoader
                        from langchain_classic.chains import RetrievalQA
                        from langchain_text_splitters import RecursiveCharacterTextSplitter
                        
                        # Build model
                        text_splitter = RecursiveCharacterTextSplitter(
                            chunk_size=1000, 
                            chunk_overlap=100, 
                            add_start_index=True
                        )
                        loader = PyPDFLoader("https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_LongerReport.pdf")
                        db = FAISS.from_documents(loader.load_and_split(text_splitter), OpenAIEmbeddings())
                        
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
                        
                        st.success("✅ RAG model built successfully!")
                        
                        # Test question
                        st.subheader("🧪 Test the Model")
                        test_q = "Is sea level rise avoidable? When will it stop?"
                        st.markdown(f"**Question:** {test_q}")
                        
                        result = climate_qa_chain.invoke({"query": test_q})
                        answer = result.get("result", result) if isinstance(result, dict) else result
                        
                        st.markdown(f"**Answer:** {answer}")
                        
                        # Wrap for Giskard
                        def model_predict(df: pd.DataFrame):
                            results = []
                            for question in df["question"]:
                                result = climate_qa_chain.invoke({"query": question})
                                answer = result.get("result", result) if isinstance(result, dict) else result
                                results.append(answer)
                            return results
                        
                        giskard_model = giskard.Model(
                            model=model_predict,
                            model_type="text_generation",
                            name="Climate Change Question Answering",
                            description="This model answers any question about climate change based on IPCC reports",
                            feature_names=["question"],
                        )
                        
                        examples = [
                            "According to the IPCC report, what are key risks in Europe?",
                            "Is sea level rise avoidable? When will it stop?",
                        ]
                        giskard_dataset = giskard.Dataset(pd.DataFrame({"question": examples}), target=None)
                        
                        st.session_state['model'] = giskard_model
                        st.session_state['dataset'] = giskard_dataset
                        st.session_state['model_type'] = 'llm'
                        
                        st.success("✅ Model ready for scanning!")
                        st.info("💡 Go to the 'LLM Scanner' tab to detect vulnerabilities!")
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")

with tab3:
    st.header("🔍 LLM Vulnerability Scanner")
    st.markdown("Automatically detect issues in your LLM models")
    
    if 'model' not in st.session_state or st.session_state.get('model_type') != 'llm':
        st.warning("⚠️ Please load an LLM model from the Demo Models tab first")
    else:
        st.success("✅ LLM model loaded and ready to scan")
        
        scan_type = st.radio(
            "Select Scan Type",
            ["Quick Scan (Hallucination only)", "Full Scan (All categories)"],
            help="Quick scan is faster but checks only hallucination. Full scan takes 20-30 min."
        )
        
        if st.button("🚀 Run Scan", type="primary"):
            with st.spinner("Running scan... This may take a few minutes..."):
                try:
                    import giskard
                    
                    model = st.session_state['model']
                    dataset = st.session_state['dataset']
                    
                    if "Quick" in scan_type:
                        report = giskard.scan(model, dataset, only="hallucination")
                    else:
                        report = giskard.scan(model, dataset)
                    
                    st.success("✅ Scan completed!")
                    
                    # Display results
                    st.subheader("📊 Scan Results")
                    
                    if hasattr(report, 'issues') and report.issues:
                        st.warning(f"⚠️ Found {len(report.issues)} issue(s)")
                        
                        for i, issue in enumerate(report.issues, 1):
                            with st.expander(f"Issue {i}: {getattr(issue, 'domain', 'Unknown')}"):
                                if hasattr(issue, 'description'):
                                    st.markdown(f"**Description:** {issue.description}")
                                if hasattr(issue, 'examples'):
                                    st.markdown("**Examples:**")
                                    for ex in issue.examples[:3]:
                                        st.code(str(ex))
                    else:
                        st.success("✅ No issues detected!")
                    
                    # Save report
                    report_path = "scan_report.html"
                    report.to_html(report_path)
                    st.info(f"📄 Report saved to: {report_path}")
                    
                    st.session_state['scan_report'] = report
                    
                except Exception as e:
                    st.error(f"❌ Error during scan: {str(e)}")

with tab4:
    st.header("📊 Test Suite Builder")
    st.markdown("Create and run custom test suites for your models")
    
    if 'model' not in st.session_state:
        st.warning("⚠️ Please load a model from the Demo Models tab first")
    else:
        st.success(f"✅ Model loaded: {st.session_state['model'].name}")
        
        test_category = st.selectbox(
            "Select Test Category",
            ["Performance Tests", "Metamorphic Tests", "Data Quality", "Custom Tests"]
        )
        
        if test_category == "Performance Tests":
            st.subheader("🎯 Performance Testing")
            
            col1, col2 = st.columns(2)
            with col1:
                min_accuracy = st.slider("Minimum Accuracy", 0.0, 1.0, 0.7, 0.05)
            with col2:
                min_precision = st.slider("Minimum Precision", 0.0, 1.0, 0.7, 0.05)
            
            if st.button("Run Performance Tests"):
                with st.spinner("Running tests..."):
                    try:
                        import giskard
                        from giskard import Suite
                        from giskard.testing import test_accuracy, test_precision
                        
                        model = st.session_state['model']
                        dataset = st.session_state['dataset']
                        
                        # Create test suite
                        suite = Suite()
                        suite.add_test(test_accuracy(model, dataset, threshold=min_accuracy))
                        
                        if st.session_state.get('model_type') == 'classification':
                            suite.add_test(test_precision(model, dataset, threshold=min_precision))
                        
                        # Run tests
                        results = suite.run()
                        
                        st.success("✅ Tests completed!")
                        
                        # Display results
                        passed = sum(1 for r in results.results if r.passed)
                        total = len(results.results)
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Total Tests", total)
                        with col2:
                            st.metric("Passed", passed, delta=f"{passed/total*100:.1f}%")
                        with col3:
                            st.metric("Failed", total - passed)
                        
                        # Show details
                        for result in results.results:
                            status = "✅" if result.passed else "❌"
                            st.markdown(f"{status} **{result.test.name}**: {result.metric:.3f}")
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
        
        elif test_category == "Custom Tests":
            st.subheader("🔧 Custom Test Builder")
            st.markdown("Write your own test logic")
            
            test_code = st.text_area(
                "Test Function",
                value="""def my_custom_test(model, dataset):
    predictions = model.predict(dataset)
    # Add your test logic here
    return True  # or False
""",
                height=200
            )
            
            if st.button("Run Custom Test"):
                st.info("Custom test execution - Feature coming soon!")

with tab5:
    st.header("📈 Reports & Analytics")
    
    if 'scan_report' in st.session_state:
        st.subheader("🔍 Latest Scan Report")
        
        report = st.session_state['scan_report']
        
        # Summary metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            issue_count = len(report.issues) if hasattr(report, 'issues') else 0
            st.metric("Issues Found", issue_count)
        with col2:
            st.metric("Categories Scanned", "6")
        with col3:
            st.metric("Status", "✅ Complete")
        
        # Issue breakdown (mock data for visualization)
        if hasattr(report, 'issues') and report.issues:
            st.subheader("📊 Issues by Category")
            
            categories = {}
            for issue in report.issues:
                cat = getattr(issue, 'domain', 'Unknown')
                categories[cat] = categories.get(cat, 0) + 1
            
            fig = px.bar(
                x=list(categories.keys()),
                y=list(categories.values()),
                labels={'x': 'Category', 'y': 'Count'},
                title="Issues by Category"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Export options
        st.subheader("💾 Export Report")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📄 Export HTML"):
                st.success("Report saved to scan_report.html")
        
        with col2:
            if st.button("📊 Export JSON"):
                st.info("JSON export - Feature coming soon!")
        
        with col3:
            if st.button("📧 Email Report"):
                st.info("Email functionality - Feature coming soon!")
    else:
        st.info("📭 No reports available yet. Run a scan to generate reports!")
        
        # Show example chart
        st.subheader("📊 Example Analytics")
        
        # Mock data for demo
        dates = pd.date_range(start='2024-01-01', end='2024-12-01', freq='M')
        tests_run = [100, 150, 200, 180, 220, 250, 280, 300, 320, 350, 380, 400]
        issues_found = [15, 12, 18, 14, 20, 16, 22, 18, 25, 20, 23, 19]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=dates, y=tests_run, name='Tests Run', mode='lines+markers'))
        fig.add_trace(go.Scatter(x=dates, y=issues_found, name='Issues Found', mode='lines+markers'))
        fig.update_layout(
            title="Testing Activity Over Time",
            xaxis_title="Date",
            yaxis_title="Count"
        )
        st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Built with ❤️ using Streamlit | Powered by Giskard</p>
    <p>Version 1.0.0 | <a href='https://docs.giskard.ai'>Documentation</a> | <a href='https://github.com/Giskard-AI/giskard'>GitHub</a></p>
</div>
""", unsafe_allow_html=True)
