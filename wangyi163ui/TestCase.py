import time
import pytest
from selenium import webdriver
from wangyi163ui.Page import Page
@pytest.fixture()
def driver():
    driver=webdriver.Edge()
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

class TestCase():
    def test_baidu(self,driver):
        f=Page(driver)
        f.luoji_lo()


