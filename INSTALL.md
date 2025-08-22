# Installation Guide

## Prerequisites
- Python 3.8 or higher
- Git
- Visual Studio Code (recommended)

## Setup Instructions

1. Clone the repository:
```bash
git clone <repository-url>
cd Python + Maths
```

2. Run the setup script:
```bash
python setup.py
```

3. Activate the virtual environment:
- Windows:
```bash
venv\Scripts\activate
```
- macOS/Linux:
```bash
source venv/bin/activate
```

4. Verify installation:
```bash
python -c "import numpy; import torch; import sentence_transformers; print('Setup successful!')"
```

## IDE Setup

### Visual Studio Code
1. Install Python extension
2. Select the virtual environment interpreter:
   - Cmd/Ctrl + Shift + P
   - "Python: Select Interpreter"
   - Choose ./venv/bin/python

### Jupyter Notebooks
1. Start Jupyter:
```bash
jupyter notebook
```
2. Navigate to notebooks/math_exercises/01_vector_operations.ipynb

## Troubleshooting

### Common Issues
1. If pip install fails, try:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

2. If virtual environment fails:
```bash
python -m venv venv --clear
```
