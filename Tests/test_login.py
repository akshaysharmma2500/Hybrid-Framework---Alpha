from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path
import json

def get_local_page_url():
    """Get local HTML file URL - Windows compatible"""
    html_file = Path(__file__).parent.parent / "app" / "login.html"
    return html_file.as_uri()

class TestPookieLogin:
    
    def test_pookie_page_loads(self, browser):
        """Test that Pookie login page loads successfully"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        email = wait.until(EC.presence_of_element_located((By.ID, "email")))
        password = wait.until(EC.presence_of_element_located((By.ID, "pass")))
        
        assert email is not None
        assert password is not None
        assert "Pookie" in browser.title

    def test_email_field_exists(self, browser):
        """Test that email input field exists and is visible"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        email_field = wait.until(EC.visibility_of_element_located((By.ID, "email")))
        assert email_field.get_attribute("type") == "email"
        assert email_field.get_attribute("placeholder") == "Enter your email"

    def test_password_field_exists(self, browser):
        """Test that password input field exists and is visible"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        password_field = wait.until(EC.visibility_of_element_located((By.ID, "pass")))
        assert password_field.get_attribute("type") == "password"
        assert password_field.get_attribute("placeholder") == "Enter your password"

    def test_login_button_exists(self, browser):
        """Test that login button exists"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        login_button = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button[type='submit']")))
        assert login_button is not None
        assert "Log In" in login_button.text

    def test_valid_login_with_data(self, browser, login_data):
        """Test valid login using fixture data"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        email_input = wait.until(EC.element_to_be_clickable((By.ID, "email")))
        password_input = wait.until(EC.element_to_be_clickable((By.ID, "pass")))
        login_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
        
        email_input.send_keys("admin@example.com")
        password_input.send_keys("admin123")
        login_button.click()
        
        success = wait.until(EC.visibility_of_element_located((By.ID, "success")))
        assert success is not None
        assert "successful" in success.text.lower()

    def test_invalid_login(self, browser):
        """Test login with invalid credentials shows error"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        email_input = wait.until(EC.element_to_be_clickable((By.ID, "email")))
        password_input = wait.until(EC.element_to_be_clickable((By.ID, "pass")))
        login_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
        
        email_input.send_keys("wronguser@example.com")
        password_input.send_keys("wrongpassword")
        login_button.click()
        
        error = wait.until(EC.visibility_of_element_located((By.ID, "error")))
        assert error is not None
        assert "incorrect" in error.text.lower()

    def test_wrong_password_only(self, browser):
        """Test login with correct email but wrong password"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        email_input = wait.until(EC.element_to_be_clickable((By.ID, "email")))
        password_input = wait.until(EC.element_to_be_clickable((By.ID, "pass")))
        login_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
        
        email_input.send_keys("admin@example.com")
        password_input.send_keys("wrongpassword")
        login_button.click()
        
        error = wait.until(EC.visibility_of_element_located((By.ID, "error")))
        assert "incorrect" in error.text.lower()

    def test_clear_fields_between_attempts(self, browser):
        """Test that fields can be cleared for multiple login attempts"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        email_input = wait.until(EC.element_to_be_clickable((By.ID, "email")))
        password_input = wait.until(EC.element_to_be_clickable((By.ID, "pass")))
        
        # First attempt
        email_input.send_keys("wrong@example.com")
        password_input.send_keys("wrong")
        
        # Clear fields
        email_input.clear()
        password_input.clear()
        
        # Verify fields are empty
        assert email_input.get_attribute("value") == ""
        assert password_input.get_attribute("value") == ""

    def test_form_elements_required(self, browser):
        """Test that form fields are marked as required"""
        url = get_local_page_url()
        browser.get(url)
        wait = WebDriverWait(browser, 10)
        
        email_input = wait.until(EC.visibility_of_element_located((By.ID, "email")))
        password_input = wait.until(EC.visibility_of_element_located((By.ID, "pass")))
        
        assert email_input.get_attribute("required") is not None
        assert password_input.get_attribute("required") is not None