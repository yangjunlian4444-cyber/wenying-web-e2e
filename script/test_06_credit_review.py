import unittest
from papge.page_login_back  import PageBackLogin
from papge.page_credit_review import PageCreditReview
from script import log
from tools import Tools


class TestCreditReview(unittest.TestCase):

    def setUp(self):
        """前置操作：启动浏览器、登录、进入审核页面并搜索选中记录"""
        # 1. 获取浏览器驱动
        self.driver = Tools.get_drivers()

        # 2. 登录操作 (根据截图，参数为 admin / HM_2025_test / 8888)
        self.back_login = PageBackLogin(self.driver)
        self.back_login.open_url()
        self.back_login.back_login(username="admin", password="HM_2023_test", code="8888")

        # 3. 进入信贷审核页面 (注意：这里调用的是 review()，而非截图中的 menu_manager())
        self.credit_rev = PageCreditReview(self.driver)
        self.credit_rev.review()

        # 4. 搜索并选择记录 (传入手机号)
        self.credit_rev.search_record("13712609662")
        self.credit_rev.select_record()

    def tearDown(self):
        """后置操作：截图、退出浏览器"""
        # 截图保存在指定路径 (根据截图)
        self.credit_rev.get_shot("credit_review_success.png")
        # 退出驱动
        Tools.quit_drivers()

    def test_01_credit_review_success(self):
        # 调用审核方法
        self.credit_rev.review_commit(note="审核通过", code="8888")
        # 打印结果
        self.credit_rev.application_record("13712609662")
        result = self.credit_rev.get_success_result()
        log.info(f"额度审核结果: {result}")
        # 断言
        assert "通过" == result
