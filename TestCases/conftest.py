from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium import webdriver
import pytest
import os
import sys
current_directory = os.path.abspath("..\\")
sys.path.append(current_directory)

@pytest.fixture()
def setup(browser):
    if str.lower(browser) == "chrome":
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    elif str.lower(browser) == "firefox":
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    elif str.lower(browser) == "edge":
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
    driver.maximize_window()
    return driver

def pytest_addoption(parser):
    parser.addoption("--browser")
    
@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")

# HTML Report

def pytest_configure(config):
    if hasattr(config, "_metadata"):
        config._metadata["Project name"] = "OrangeHRM"
        config._metadata["Module Name"] = "Login"
        config._metadata["Tester"] = "Rares"