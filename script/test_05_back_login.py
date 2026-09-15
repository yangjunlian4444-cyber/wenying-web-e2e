

from papge.page_login_back import   PageBackLogin
from script import log
from tools import Tools


class TestBackLogin:
    def setup_method(self):
        # 前置：创建 driver（整个测试类共用一个）
        self.driver = Tools.get_drivers()

    def teardown_method(self):
        # 后置：退出浏览器
        Tools.quit_drivers()

    # 测试用例

    def test01_back_login_success(self):
        """后台登录 - 成功场景"""
        self.login_back = PageBackLogin(self.driver)

        # 打开后台登录页
        self.login_back.open_url()

        # 输入正确的用户名 / 密码 / 验证码
        self.login_back.back_login("admin", "HM_2023_test", "8888")

        # 获取登录成功后的结果文本
        result = self.login_back.get_success_result()
        log.info(f"登录成功结果:{result}")

        # 断言：成功结果中包含用户名
        assert "admin" in result

