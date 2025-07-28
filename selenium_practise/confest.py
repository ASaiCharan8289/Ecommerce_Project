import pytest
from selenium import webdriver

url = 'https://magento.softwaretestingboard.com/'


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get(url)
    yield driver
    driver.close()