# 🐢 Giskard Web Interface

A beautiful, interactive web interface for the Giskard AI testing platform built with Streamlit.

## Features

### 🏠 Home Dashboard
- Overview of Giskard capabilities
- Platform statistics
- Quick navigation to all features

### 🎯 Demo Models
- **Titanic Classification**: Test a pre-built classifier on the Titanic dataset
- **Climate QA (LLM)**: Build and test a RAG system using IPCC climate reports
- **Additional demos**: Linear regression, NLP sentiment analysis

### 🔍 LLM Scanner
- Automatic vulnerability detection for LLM models
- Quick scan (hallucination only) or full scan (all categories)
- Detects:
  - Hallucinations
  - Harmful content generation
  - Prompt injection vulnerabilities
  - Robustness issues
  - Stereotypes & discrimination
  - Sensitive information disclosure

### 📊 Test Suite Builder
- Create custom test suites
- Performance testing (accuracy, precision, recall)
- Metamorphic testing
- Data quality checks
- Custom test logic support

### 📈 Reports & Analytics
- Interactive visualizations
- Issue breakdown by category
- Export options (HTML, JSON)
- Historical trend analysis

## Quick Start

### 1. Launch the Web Interface

**Option A: Double-click the batch file**
```
launch_web_app.bat
```

**Option B: PowerShell command**
```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard streamlit run giskard_web_app.py
```

### 2. Open in Browser

The app will automatically open at: **http://localhost:8501**

If it doesn't open automatically, navigate to the URL manually.

### 3. Try a Demo

1. Go to the **Demo Models** tab
2. Select "Tabular Classification"
3. Click "Run Titanic Demo"
4. View results and predictions
5. Navigate to **Test Suite** to run tests

## Usage Examples

### Running the Titanic Demo

1. **Demo Models** tab → Select "Tabular Classification"
2. Click "Run Titanic Demo"
3. View sample data and predictions
4. Model is automatically wrapped for Giskard
5. Go to **Test Suite** tab to run performance tests

### Testing an LLM Model

1. **Demo Models** tab → Select "LLM - Climate QA"
2. Enter your OpenAI API key
3. Click "Build Climate QA Model" (takes 3-5 minutes)
4. Once built, go to **LLM Scanner** tab
5. Choose scan type and run
6. View detected vulnerabilities in **Reports** tab

### Creating Custom Tests

1. Load a model from demos
2. Go to **Test Suite** tab
3. Select test category
4. Configure test parameters
5. Run tests and view results

## Requirements

All dependencies are already installed in your `giskard` conda environment:
- streamlit
- plotly
- giskard
- pandas
- And all demo dependencies

## Features Overview

### Interactive UI Components

- **Real-time model testing**: Test models directly in the browser
- **Visual analytics**: Charts and graphs for insights
- **Export functionality**: Save reports in multiple formats
- **Session state**: Models and results persist across tabs
- **Responsive design**: Works on desktop and tablet

### Supported Model Types

- ✅ Classification models
- ✅ Regression models
- ✅ LLM/Text generation models
- ✅ RAG systems
- ✅ Custom prediction functions

### Test Categories

1. **Performance Tests**
   - Accuracy, Precision, Recall, F1
   - Confusion matrices
   - ROC curves

2. **LLM Vulnerability Scans**
   - Hallucination detection
   - Harmful content
   - Prompt injection
   - Sycophantic behavior

3. **Metamorphic Tests**
   - Invariance checks
   - Directional expectations
   - Statistical tests

4. **Custom Tests**
   - Write your own test logic
   - Python-based test functions

## Troubleshooting

### Port Already in Use

If port 8501 is busy:
```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard streamlit run giskard_web_app.py --server.port 8502
```

### Missing Dependencies

If you get import errors:
```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard pip install streamlit plotly
```

### OpenAI API Key Issues

For LLM demos, make sure your API key is valid:
- Get it from: https://platform.openai.com/api-keys
- Enter it in the web interface when prompted
- It's only stored in the session (not saved to disk)

## Advanced Usage

### Custom Configuration

Edit the Streamlit config by creating `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#2E7D32"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
port = 8501
enableCORS = false
enableXsrfProtection = true
```

### Adding Custom Demos

You can extend the demo models by modifying `giskard_web_app.py`:

1. Add a new option in the demo_type selectbox
2. Implement the model loading logic
3. Wrap with Giskard's Model and Dataset classes
4. Store in session_state

### Integration with CI/CD

The web interface can be run in headless mode for automated testing:

```powershell
& "C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard python -c "
import giskard
from giskard.demo.titanic_classification import get_model_and_df
model, test_df = get_model_and_df()
# Run your tests here
"
```

## Architecture

```
giskard_web_app.py (Main Streamlit app)
├── Home Tab (Dashboard)
├── Demo Models Tab (Pre-built examples)
├── LLM Scanner Tab (Vulnerability detection)
├── Test Suite Tab (Custom tests)
└── Reports Tab (Analytics & exports)
```

## API Reference

The web app uses Giskard's Python API:

- `giskard.Model()` - Wrap prediction functions
- `giskard.Dataset()` - Wrap pandas DataFrames
- `giskard.scan()` - Run vulnerability scans
- `giskard.Suite()` - Create test suites
- `giskard.testing.*` - Individual test functions

## Screenshots

### Home Dashboard
Clean, modern interface with quick navigation

### Demo Models
Interactive model selection and testing

### LLM Scanner
Real-time vulnerability scanning with progress indicators

### Test Suite
Configurable test parameters and instant results

### Reports
Visual analytics with charts and export options

## Support

- 📚 Documentation: https://docs.giskard.ai
- 💬 Discord: https://gisk.ar/discord
- 🐛 Issues: https://github.com/Giskard-AI/giskard/issues
- 📧 Email: support@giskard.ai

## License

This web interface is part of the Giskard project and follows the same Apache 2.0 license.

---

**Built with ❤️ using Streamlit and Giskard**
