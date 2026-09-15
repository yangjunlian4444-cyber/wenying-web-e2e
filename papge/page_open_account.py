# 创建开通资金托管页面的类
import time

from selenium.webdriver.common.by import By

from base.page_base import BasePage
from config import BASE_URL


class PageOpenAccount(BasePage):
    """开通资金托管页面对象"""

    def __init__(self, driver):
        super().__init__(driver)

        # ========== 元素定位 ==========
        # "立即开通"按钮
        self.im_open = (By.LINK_TEXT, "立即开通")
        # 真实姓名输入框
        self.real_name = (By.NAME, "realname")
        # 身份证号输入框
        self.card_id = (By.NAME, "card_id")
        # "确认提交"按钮
        self.submit_btn = (By.CSS_SELECTOR, '#safeName > div:nth-child(5) > div > input')
        # 资金托管按钮（angluar 相关）
        self.im_btn = (By.CSS_SELECTOR, "#successForm > input")
        # 成功结果（body 整体，用于判断页面是否变化）
        self.success_result = (By.CSS_SELECTOR, "body")

    # ========== 页面跳转 ==========
    def open_url(self):
        """打开登录页（资金托管需要先登录）"""
        self.driver.get(BASE_URL + "/common/member/login")

    # ========== 业务操作 ==========
    def open_account(self, real_name, card_id):
        """
        开通资金托管

        :param real_name: 真实姓名
        :param card_id: 身份证号
        """
        self.base_click(self.im_open)
        self.base_input(self.real_name, real_name)
        self.base_input(self.card_id, card_id)
        self.base_click(self.submit_btn)
        self.base_click(self.im_btn)
        self.base_switch_handle(self.success_result)

    # ========== 结果获取 ==========
    def get_success_result(self):
        """获取开通结果（如果新开窗口，需先切换）"""
        ele = self.base_switch_handle(self.success_result)
        return ele.text


if __name__ == '__main__':
    from tools import Tools

    driver = Tools.get_drivers()
    page = PageOpenAccount(driver)
    page.open_url()
    # 注意：真实调用时，参数应从外部传入
    page.open_account()
    time.sleep(5)
    Tools.quit_drivers()