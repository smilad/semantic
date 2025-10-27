#!/usr/bin/env python3
"""
Script to clean up Python cache files and __pycache__ directories
"""

import os
import shutil
import sys
from pathlib import Path


def clean_python_cache():
    """Remove all __pycache__ directories and .pyc files from the project"""
    project_root = Path(__file__).parent
    removed_count = 0
    
    print("🧹 Cleaning Python cache files...")
    
    # Find and remove __pycache__ directories
    for pycache_dir in project_root.rglob("__pycache__"):
        if "venv" not in str(pycache_dir):  # Skip virtual environment
            print(f"  Removing: {pycache_dir}")
            shutil.rmtree(pycache_dir)
            removed_count += 1
    
    # Find and remove .pyc files
    for pyc_file in project_root.rglob("*.pyc"):
        if "venv" not in str(pyc_file):  # Skip virtual environment
            print(f"  Removing: {pyc_file}")
            pyc_file.unlink()
            removed_count += 1
    
    # Find and remove .pyo files
    for pyo_file in project_root.rglob("*.pyo"):
        if "venv" not in str(pyo_file):  # Skip virtual environment
            print(f"  Removing: {pyo_file}")
            pyo_file.unlink()
            removed_count += 1
    
    print(f"✅ Cleaned up {removed_count} cache files/directories")
    
    # Also clean up any .DS_Store files on macOS
    ds_store_count = 0
    for ds_store in project_root.rglob(".DS_Store"):
        if "venv" not in str(ds_store):  # Skip virtual environment
            print(f"  Removing: {ds_store}")
            ds_store.unlink()
            ds_store_count += 1
    
    if ds_store_count > 0:
        print(f"✅ Also cleaned up {ds_store_count} .DS_Store files")


if __name__ == "__main__":
    clean_python_cache()
