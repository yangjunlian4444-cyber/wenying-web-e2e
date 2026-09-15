#创建注册页面的类
import time

from selenium.webdriver.common.by import By

from base.page_base import BasePage
from config import BASE_URL
from tools import Tools


class PageRegister(BasePage):

#创建实例对象的属性
    def __init__(self, driver):
        self.driver = driver
        super().__init__(driver)
        self.phone = (By.ID, 'phone')
        self.password2 = (By.ID, 'password')
        self.verifycode = (By.ID, 'verifycode')
        self.get_phone_code = (By.ID, 'get_phone_code')
        self.phone_code = (By.ID, 'phone_code')
        self.register_button = (By.CLASS_NAME, 'lg-btn')
        self.success_result = (By.CSS_SELECTOR, 'div.reg-step-last > h1')
        self.fail_result = (By.CSS_SELECTOR, 'body > div.ng-scope > div.header > div > div.header-cont > div > div > div.enter-box.fr.regFinish.ng-scope')

#跳转的方法
    def get_url(self):
        self.driver.get(BASE_URL + "/common/member/reg")


#创建实例对象的方法,输入
    def register(self, phone, password2, verifycode, phone_code):
        self.base_input(self.phone, phone)
        self.base_input(self.password2, password2)
        self.base_input(self.verifycode, verifycode)
        self.base_click(self.get_phone_code)
        self.base_input(self.phone_code, phone_code)
        time.sleep(3)
        self.base_click(self.register_button)

#返回成功和失败
    def get_success_result(self):
        ele = self.fd_element(self.success_result)
        text = self.driver.execute_script("return arguments[0].textContent;", ele)
        print(">>> textContent:", repr(text))
        return text

    def get_fail_result(self):
        result=self.fd_element(self.fail_result).text
        return result

#调用方法进行检测
if __name__ == '__main__':
    page_register=PageRegister(Tools.get_drivers())
    page_register.get_url()
    page_register.register("18862626280", "123456yjl", "8888",'666666')

time.sleep(5)
