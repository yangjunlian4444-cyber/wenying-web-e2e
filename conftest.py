import pytest
from selenium import webdriver

from papge.papge_login import PageLogin


@pytest.fixture(scope="function")
def browser():
    driver = webdriver.Edge()   # 不传 service，Selenium 自动管理驱动
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def a_login(browser):
    page_login = PageLogin(browser)
    page_login.get_url()
    return page_login