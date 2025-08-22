import os
import sys
import subprocess
import venv

def create_virtual_environment():
    """Create a virtual environment"""
    venv.create('venv', with_pip=True)

def get_python_executable():
    """Get the Python executable path based on the OS"""
    if sys.platform == 'win32':
        return os.path.join('venv', 'Scripts', 'python.exe')
    return os.path.join('venv', 'bin', 'python')

def install_requirements():
    """Install required packages"""
    python_exe = get_python_executable()
    subprocess.run([python_exe, '-m', 'pip', 'install', '-r', 'requirements.txt'])

def create_directory_structure():
    """Create project directory structure"""
    directories = [
        'notebooks/python_basics',
        'notebooks/math_exercises',
        'notebooks/ai_102_prep',
        'system_design',
        'practice/mini_ai_tasks',
        'practice/math_implementations'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        
    print("Directory structure created successfully!")

def setup_environment():
    """Main setup function"""
    print("Setting up AI Learning Environment...")
    
    # Create virtual environment
    print("Creating virtual environment...")
    create_virtual_environment()
    
    # Install requirements
    print("Installing required packages...")
    install_requirements()
    
    # Create directory structure
    print("Creating project structure...")
    create_directory_structure()
    
    print("\nSetup completed successfully!")
    print("\nTo activate the virtual environment:")
    if sys.platform == 'win32':
        print("    venv\\Scripts\\activate")
    else:
        print("    source venv/bin/activate")

if __name__ == "__main__":
    setup_environment()
