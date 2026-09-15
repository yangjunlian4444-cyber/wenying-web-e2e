#定义页面类
from selenium.webdriver.common.by import By

from base.page_base import BasePage
from config import BASE_URL


class PageCreditApplication(BasePage):
#定义页面元素
    def __init__(self,driver):
        self.driver=driver
        super().__init__(driver)
        self.role=(By.XPATH,'//*[@id="mlayout"]/div[2]/div[2]/div[1]/a')
        self.application=(By.LINK_TEXT,'申请额度')
        self.money=(By.ID,'amount_account')
        self.detail=(By.NAME,'remark')
        self.code=(By.ID,'verifycode')
        self.submit=(By.CSS_SELECTOR,'.btn-submit.btn-md')
        self.success_result=(By.XPATH,'//*[@id="amount_list"]/tr[2]/td[3]')


    def switch_role(self):
        self.base_click(self.role)

    def click_application(self):
        self.base_click(self.application)

    def credit_application(self,money,detail,code):
        self.base_input(self.money,money)
        self.base_input(self.detail,detail)
        self.base_input(self.code,code)
        self.base_click(self.submit)


    def get_success_result(self):
        result = self.fd_element(self.success_result).text
        return result




