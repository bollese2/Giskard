# Setting Up Giskard with Compatible Python

Your system currently has Python 3.13.9, but Giskard requires Python 3.9-3.12.

## Option 1: Install Python 3.11 (Recommended)

### Download and Install:
1. Go to https://www.python.org/downloads/
2. Download **Python 3.11.11** (latest 3.11 version)
3. During installation:
   - ✅ Check "Add Python 3.11 to PATH"
   - ✅ Choose "Customize installation"
   - ✅ Install for all users (optional)
   - ✅ Make sure py launcher is updated

### After Installation:
```powershell
# Verify Python 3.11 is available
py --list

# Should show both versions:
# -V:3.13 *
# -V:3.11

# Create a virtual environment with Python 3.11
cd C:\Users\bolle\Giskard\giskard-oss-main
py -3.11 -m venv venv311

# Activate the virtual environment
.\venv311\Scripts\Activate.ps1

# Install Giskard
pip install -e .

# Or install from PyPI
pip install "giskard[llm]" -U
```

## Option 2: Use Anaconda/Miniconda (Alternative)

### Install Miniconda:
1. Download from https://docs.conda.io/en/latest/miniconda.html
2. Install Miniconda for Windows

### Create Environment:
```powershell
# Create conda environment with Python 3.11
conda create -n giskard python=3.11 -y

# Activate environment
conda activate giskard

# Navigate to project
cd C:\Users\bolle\Giskard\giskard-oss-main

# Install Giskard in development mode
pip install -e .
```

## Option 3: Quick Test with Docker (No Local Install)

```powershell
# Run Giskard in a Docker container with Python 3.11
docker run -it --rm -v ${PWD}:/workspace -w /workspace python:3.11-slim bash

# Inside container:
pip install "giskard[llm]"
python run_demo.py
```

## After Setup - Running Giskard

Once you have Python 3.11 installed and activated:

### Run the Demo:
```powershell
python run_demo.py
```

### Run Jupyter Notebooks:
```powershell
pip install jupyter
jupyter notebook docs/getting_started/quickstart/
```

### Interactive Python:
```python
import giskard
from giskard.demo.titanic_classification import get_model_and_df

# Load model and data
model, test_df = get_model_and_df()

# Wrap for Giskard
wrapped_model = giskard.Model(
    model=model,
    model_type="classification",
    name="Titanic Classifier",
    feature_names=[col for col in test_df.columns if col != 'Survived'],
    classification_labels=["no", "yes"]
)

wrapped_dataset = giskard.Dataset(
    df=test_df,
    target="Survived"
)

# Scan for issues
scan_results = giskard.scan(wrapped_model, wrapped_dataset)
```

## Troubleshooting

### PowerShell Execution Policy Error:
If you get an error activating the virtual environment:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Multiple Python Versions:
Check available versions:
```powershell
py --list
```

Use specific version:
```powershell
py -3.11 script.py
```
