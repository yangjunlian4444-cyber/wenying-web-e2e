import time

from pandas.io.formats.style_render import CSSStyles
from selenium.webdriver.common.by import By

from base.page_base import BasePage
from config import BASE_URL
from tools import Tools


#创建登录页面的类
class PageLogin(BasePage):

#创建实例对象的属性
    def __init__(self, driver):
        self.driver = driver
        super().__init__(driver)
        self.username=(By.ID,'keywords')
        self.password=(By.ID,'password')
        self.login_button=(By.ID,'login-btn')
        self.success_result=(By.CLASS_NAME,'a-link1')
        self.fail_result=(By.CSS_SELECTOR,'#err')



# 跳转的方法
    def get_url(self):
        self.driver.get(BASE_URL + "/common/member/login")

#创建实例对象的方法
# 注意加个*号不然成了((By.ID,'keywords')),要解包
    def login(self, username, password):
        # ele1=self.fd_element(self.username)
        # ele1.clear()
        # ele1.send_keys('16662626689')
        self.base_input(self.username, username)
        self.base_input(self.password, password)
        # ele3=self.fd_element(self.login_button)
        # ele3.click()
        self.base_click(self.login_button)
        time.sleep(2)

    def get_success_result(self):
        result=self.fd_element(self.success_result).text
        return result

    def get_fail_result(self):
        result=self.fd_element(self.fail_result).text
        return result


#调用对象的方法,判断当前这个 .py 文件是被"直接运行"，还是被"当作模块 import 到别的文件里"。
if __name__ == '__main__':
    papage_login = PageLogin(Tools.get_drivers())
    papage_login.get_url()
    papage_login.login()

time.sleep(2)