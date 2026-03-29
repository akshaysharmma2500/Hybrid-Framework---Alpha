from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path

def get_local_page_url():
    """Get local HTML file URL - Windows compatible"""
    html_file = Path(__file__).parent.parent / "app" / "login.html"
    return html_file.as_uri()

def test_pookie_login_page_loads(browser):
    """Test that Pookie login page loads successfully"""
    url = get_local_page_url()
    browser.get(url)
    wait = WebDriverWait(browser, 10)
    
    email = wait.until(EC.presence_of_element_located((By.ID, "email")))
    password = wait.until(EC.presence_of_element_located((By.ID, "pass")))
    
    assert email is not None and password is not None
    assert "Pookie" in browser.title

def test_pookie_page_title(browser):
    """Test that Pookie page has correct title"""
    url = get_local_page_url()
    browser.get(url)
    assert "Login - Pookie" in browser.title

def test_pookie_logo_visible(browser):
    """Test that Pookie logo/heading is visible"""
    url = get_local_page_url()
    browser.get(url)
    wait = WebDriverWait(browser, 10)
    
    heading = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    assert "POOKIE" in heading.text

def test_pookie_valid_login(browser):
    """Test valid login with correct credentials"""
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

def test_pookie_invalid_login(browser):
    """Test login with invalid credentials"""
    url = get_local_page_url()
    browser.get(url)
    wait = WebDriverWait(browser, 10)
    
    email_input = wait.until(EC.element_to_be_clickable((By.ID, "email")))
    password_input = wait.until(EC.element_to_be_clickable((By.ID, "pass")))
    login_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
    
    email_input.send_keys("wrong@example.com")
    password_input.send_keys("wrongpass")
    login_button.click()
    
    error = wait.until(EC.visibility_of_element_located((By.ID, "error")))
    assert error is not None
    assert "incorrect" in error.text.lower()

def test_pookie_email_field_type(browser):
    """Test that email field is type email"""
    url = get_local_page_url()
    browser.get(url)
    wait = WebDriverWait(browser, 10)
    
    email_field = wait.until(EC.visibility_of_element_located((By.ID, "email")))
    assert email_field.get_attribute("type") == "email"

def test_pookie_password_field_type(browser):
    """Test that password field is type password"""
    url = get_local_page_url()
    browser.get(url)
    wait = WebDriverWait(browser, 10)
    
    password_field = wait.until(EC.visibility_of_element_located((By.ID, "pass")))
    assert password_field.get_attribute("type") == "password"