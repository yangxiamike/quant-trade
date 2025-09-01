import pytest
import os
import shutil
from pathlib import Path
from src.config.settings import DATA_DIR, LOG_DIR

@pytest.fixture(autouse=True)
def setup_test_environment():
    """Setup test environment before each test"""
    # Create test directories
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(LOG_DIR, exist_ok=True)
    
    yield
    
    # Cleanup after tests
    shutil.rmtree(DATA_DIR)
    shutil.rmtree(LOG_DIR)