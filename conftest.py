import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture()
def driver():
    options = Options()
    
    # Chrome ko "password breach warning" popup बन्द गर्ने
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
         "profile.password_manager_leak_detection": False 
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-features=PasswordLeakDetection")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()
    if result.when == "call":
        driver = item.funcargs['driver']
        if result.failed:
            folder = "screenshots/failed"
        elif result.passed:
            folder = "screenshots/passed"
        else:
            return
        os.makedirs(folder, exist_ok=True)
        screenshot_path = os.path.join(folder, f"{item.name}.png")
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")