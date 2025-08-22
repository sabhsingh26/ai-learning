# Detailed Setup Guide

## 1. Virtual Environment Setup
The setup script creates an isolated Python environment for your project:
- Uses Python's built-in `venv` module
- Creates a new directory called `venv`
- Keeps project dependencies separate from system Python
- Prevents conflicts between different projects

## 2. Directory Structure
The script creates the following organization:
```
notebooks/
  ├── python_basics/    # Basic Python tutorials and exercises
  ├── math_exercises/   # Linear algebra and math notebooks
  └── ai_102_prep/     # Azure AI-102 preparation materials

practice/
  ├── mini_ai_tasks/   # Small AI implementation projects
  └── math_implementations/  # Math concept implementations

system_design/         # System architecture documentation
```

## 3. Package Installation
The requirements.txt includes:
- numpy: For mathematical operations
- pandas: For data manipulation
- matplotlib/seaborn: For visualization
- scikit-learn: For machine learning tools
- sentence-transformers: For text embeddings
- torch: Deep learning framework
- jupyter: For interactive notebooks
- azure-ai-textanalytics: For Azure AI services

## 4. How to Use

### First Time Setup
1. Open terminal/command prompt
2. Navigate to project directory:
   ```bash
   cd "Documents/AI/Progressive plan Final/Python + Maths"
   ```
3. Run setup:
   ```bash
   python setup.py
   ```

### Daily Usage
1. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
2. Start Jupyter:
   ```bash
   jupyter notebook
   ```
3. Navigate to notebooks/math_exercises to start learning

### Common Commands
```bash
# Check installed packages
pip list

# Install new package
pip install package_name

# Update requirements.txt
pip freeze > requirements.txt

# Deactivate virtual environment
deactivate
```

## 5. What Happens During Setup

1. **Virtual Environment Creation**
   - Creates isolated Python environment
   - Installs fresh pip

2. **Package Installation**
   - Reads requirements.txt
   - Downloads and installs all dependencies
   - Sets up proper versions

3. **Directory Creation**
   - Makes all necessary folders
   - Prepares workspace structure

## 6. Troubleshooting

### If virtual environment fails:
```bash
# Remove existing venv
rm -rf venv  # Mac/Linux
rmdir /s /q venv  # Windows

# Create new environment
python -m venv venv
```

### If package installation fails:
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Retry installation
pip install -r requirements.txt
```

## 7. IDE Integration

### VS Code
1. Install Python extension
2. Select interpreter:
   - Press Cmd/Ctrl + Shift + P
   - Type "Python: Select Interpreter"
   - Choose ./venv/bin/python

### PyCharm
1. Open project
2. Set project interpreter to venv/bin/python
3. Wait for indexing to complete

## 8. GitHub Repository Setup

### Repository Location

#### For Mac Users
1. Open Terminal (you can find it using Spotlight search: Cmd + Space, type "Terminal")
2. Navigate to project root using one of these methods:
   ```bash
   # Method 1: Direct path navigation
   cd ~/Documents/AI/Progressive\ plan\ Final/Python\ +\ Maths
   
   # Method 2: Step by step navigation (safer for beginners)
   cd ~              # Go to home directory
   cd Documents
   cd AI
   cd "Progressive plan Final"
   cd "Python + Maths"
   
   # Method 3: Drag and drop
   # Type 'cd ' (with a space) in Terminal
   # Then drag the 'Python + Maths' folder from Finder into Terminal
   # Press Enter
   ```
3. Verify location:
   ```bash
   pwd   # Print working directory
   ls    # List files
   ```

> **Pro Tip**: In Mac Terminal, you can:
> - Use Tab key for auto-completion
> - Use `\` before spaces in folder names
> - Use quotes around folder names with spaces

#### For Windows Users
1. Open Command Prompt
2. Navigate to project root:
   ```bash
   cd "C:\Users\YourUsername\Documents\AI\Progressive plan Final\Python + Maths"
   ```
3. Verify location:
   ```bash
   dir   # List files
   ```

### Initial Setup
1. Create a new repository on GitHub:
   - Go to github.com
   - Click "New repository"
   - Name it "ai-math-learning"
   - Keep it public (or private)
   - Don't initialize with README (we have one)

2. Initialize local repository:
   ```bash
   # Initialize git repository
   git init

   # Create .gitignore file for Python
   echo "# Python generated files
   venv/
   __pycache__/
   .ipynb_checkpoints/
   *.pyc
   .env" > .gitignore

   # Add your files
   git add .

   # Create initial commit
   git commit -m "Initial project setup"

   # Add remote repository
   git remote add origin https://github.com/YOUR_USERNAME/ai-math-learning.git

   # Push to GitHub
   git branch -M main
   git push -u origin main
   ```

### Daily GitHub Workflow
```bash
# Check status
git status

# Add new/modified files
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push origin main

# Pull latest changes (when working across machines)
git pull origin main
```

### Best Practices
1. Commit frequently with meaningful messages
2. Always pull before starting new work
3. Keep sensitive information (API keys) in .env file
4. Check .gitignore before committing

### Collaboration
1. Create branches for features:
   ```bash
   git checkout -b week1-vectors
   ```
2. Push branch:
   ```bash
   git push origin week1-vectors
   ```
3. Create Pull Request on GitHub
4. Merge after review

### Pro Tip: Repository Location Check
Before initializing git:
```bash
pwd  # Print working directory
# Should show: /Users/singh/Documents/AI/Progressive plan Final/Python + Maths
```

If wrong location:
```bash
# DO NOT initialize git in wrong location
# Instead, navigate to correct directory first
cd "/Users/singh/Documents/AI/Progressive plan Final/Python + Maths"
```

## 9. Common Terminal Problems and Solutions

### Terminal Navigation Issues
1. **Space in Folder Names**
   ```bash
   # Wrong ❌
   cd Documents/AI/Progressive plan Final
   
   # Correct ✅
   cd Documents/AI/"Progressive plan Final"
   # OR
   cd Documents/AI/Progressive\ plan\ Final
   ```

2. **Permission Denied**
   ```bash
   # If you see "Permission denied"
   sudo chmod 755 "Python + Maths"
   # Enter your computer password when prompted
   ```

3. **Command Not Found**
   ```bash
   # If 'python' not found on Mac
   # Install Python using Homebrew
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   brew install python
   
   # Verify installation
   python3 --version
   ```

4. **Python vs Python3**
   ```bash
   # If 'python' doesn't work, try:
   python3 setup.py
   pip3 install -r requirements.txt
   ```

### Git Terminal Issues
1. **Git Not Installed**
   ```bash
   # For Mac
   brew install git
   
   # Verify installation
   git --version
   ```

2. **Git Authentication**
   ```bash
   # Set your Git credentials
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   
   # Use GitHub token instead of password
   # Go to GitHub → Settings → Developer Settings → Personal Access Tokens
   ```

### Quick Fixes
- **Clear terminal**: `clear` (Mac/Linux) or `cls` (Windows)
- **Stop running command**: Press `Ctrl + C`
- **View hidden files**: `ls -a` (Mac/Linux) or `dir /a` (Windows)
- **Go back one directory**: `cd ..`
- **Go to home directory**: `cd ~`

### Terminal Pro Tips
- Press `↑` (up arrow) to see previous commands
- Use `Tab` for auto-completion
- Type `open .` (Mac) to open current directory in Finder
- Use `pwd` to check current location
