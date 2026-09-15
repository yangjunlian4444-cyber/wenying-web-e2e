
from script import log
from papge.papge_login import PageLogin

from papge.page_credit_application import PageCreditApplication
from tools import Tools



#类
class TestCreditApplication():


    def setup_method(self):
        # 前置：创建 driver（整个测试类共用一个）
        self.driver = Tools.get_drivers()
        self.page_login = PageLogin(self.driver)

        # 打开登录页
        self.page_login.get_url()

        # 登录（后续操作都依赖登录成功）
        self.page_login.login(username="18862626280", password="123456yjl")


    def teardown_method(self):
        # 后置：退出浏览器
        Tools.quit_drivers()
#测试用例

    def test01_credit_application_success(self):

        self.credit_page=PageCreditApplication(self.driver)
        self.credit_page.switch_role()
        self.credit_page.click_application()
        self.credit_page.credit_application("100000","测试","8888")
        result=self.credit_page.get_success_result()
        log.info(f"额度申请结果:{result}")
        assert "100,000.00" == result
        self.credit_page.get_shot("credit_success.png")




