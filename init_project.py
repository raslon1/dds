#!/usr/bin/env python3

import os
import subprocess
import sys

def run_command(command, shell=False):
    """Run a command and return the result."""
    try:
        result = subprocess.run(command, shell=shell, check=True, 
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, 
                              text=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}")
        print(f"Error output: {e.stderr}")
        return None

def main():
    print("Initializing DDS project...")
    
    # Check if Python is available
    python_version = run_command("python3 --version")
    if not python_version:
        print("Python 3 is not installed or not available in PATH")
        return 1
    
    print(f"Found {python_version}")
    
    # Create virtual environment
    print("Creating virtual environment...")
    if not run_command("python3 -m venv venv"):
        print("Failed to create virtual environment")
        return 1
    
    # Activate virtual environment and install dependencies
    print("Installing dependencies...")
    if os.name == 'nt':  # Windows
        pip_path = "venv\\Scripts\\pip"
    else:  # Unix/Linux/macOS
        pip_path = "venv/bin/pip"
    
    if not run_command(f"{pip_path} install -r requirements.txt"):
        print("Failed to install dependencies")
        return 1
    
    # Apply migrations
    print("Applying database migrations...")
    if os.name == 'nt':  # Windows
        python_path = "venv\\Scripts\\python"
    else:  # Unix/Linux/macOS
        python_path = "venv/bin/python"
        
    if not run_command(f"{python_path} manage.py migrate"):
        print("Failed to apply migrations")
        return 1
    
    print("Project initialized successfully!")
    print("\nTo start the development server, run:")
    print(f"  {python_path} manage.py runserver")
    print("\nTo create a superuser, run:")
    print(f"  {python_path} manage.py createsuperuser")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())