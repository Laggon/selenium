from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import pytest
import time

@pytest.fixture
def driver():
    service = Service()
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()

def test_open_wildberries_main_page(driver):
    driver.get("https://www.wildberries.ru/")
    time.sleep(3)

    assert "Wildberries" in driver.title or "wildberries.ru" in driver.current_url
