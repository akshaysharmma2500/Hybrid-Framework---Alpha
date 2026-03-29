import pytest
import json
import os
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from Utils.config import BASE_URL

@pytest.fixture(scope="session")
def base_url():
    """Fixture to provide base URL"""
    return BASE_URL

@pytest.fixture
def login_data():
    """Fixture to load login test data"""
    # Get the project root directory
    project_root = Path(__file__).parent
    data_file = project_root / "Data" / "test_Data.json"
    
    if not data_file.exists():
        # Create default test data if file doesn't exist
        return {
            "valid_user": {
                "username": "admin@example.com",
                "password": "admin123"
            }
        }
    
    with open(data_file, "r", encoding="utf-8") as f:
        return json.load(f)

@pytest.fixture
def browser():
    """Fixture to setup and teardown browser"""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless")  # optional for headless mode
    
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()), 
        options=options
    )
    yield driver
    driver.quit()