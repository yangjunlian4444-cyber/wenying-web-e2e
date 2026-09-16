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

# import pytest
# import tempfile
# import shutil
# from selenium import webdriver
# from selenium.webdriver.edge.options import Options as EdgeOptions
#
# from papge.papge_login import PageLogin
#
#
# @pytest.fixture(scope="function")
# def browser():
#     options = EdgeOptions()
#
#     # 1. 无头模式（Jenkins 无桌面环境必须）
#     options.add_argument("--headless=new")
#
#     # 2. 每次使用独立的临时用户数据目录，避免冲突
#     user_data_dir = tempfile.mkdtemp(prefix="edge_profile_")
#     options.add_argument(f"--user-data-dir={user_data_dir}")
#
#     # 3. 稳定性相关参数
#     options.add_argument("--no-sandbox")
#     options.add_argument("--disable-dev-shm-usage")
#     options.add_argument("--disable-gpu")
#     options.add_argument("--window-size=1920,1080")
#
#     driver = webdriver.Edge(options=options)
#
#     # 注意：无头模式下 maximize_window() 可能不生效，用 window-size 代替
#     # driver.maximize_window()   # 建议注释掉
#     driver.implicitly_wait(10)
#
#     yield driver
#
#     driver.quit()
#     # 4. 清理临时目录
#     shutil.rmtree(user_data_dir, ignore_errors=True)
#
#
# @pytest.fixture(scope="function")
# def a_login(browser):
#     page_login = PageLogin(browser)
#     page_login.get_url()
#     return page_login