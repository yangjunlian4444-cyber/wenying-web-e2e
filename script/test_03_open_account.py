# 测试：开通资金托管
from config import *
from papge.papge_login import PageLogin
from papge.page_open_account import PageOpenAccount
from script import log
from tools import Tools


class TestOpenAccount:
    """开通资金托管测试类"""

    def setup_method(self):
        # 前置：创建 driver（整个测试类共用一个）
        self.driver = Tools.get_drivers()

        # 创建页面对象（登录页 + 开通页共用同一个 driver）
        self.page_login = PageLogin(self.driver)
        self.page_open = PageOpenAccount(self.driver)

        # 打开登录页
        self.page_login.get_url()

        # 登录（后续操作都依赖登录成功）
        self.page_login.login(username="10712609662", password="12345yjl")

    def teardown_method(self):
        # 后置：退出浏览器
        Tools.quit_drivers()

    def test_01_open_account_success(self):
        # 准备数据


        # 调用方法：开通资金托管
        self.page_open.open_account(real_name=NAME, card_id=CARD)

        # 打印结果
        result = self.page_open.get_success_result()
        print(f"开通结果:{result}")
        log.info(f"开通结果:{result}")

        # 断言
        assert "OK" in result