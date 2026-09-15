import pytest

from papge.papge_login import PageLogin
from script import log
from tools import Tools


class TestLogin:

    def setup_method(self):
        self.driver=Tools.get_drivers()
        self.page_login=PageLogin(self.driver)
        self.page_login.get_url()


    def teardown_method(self):
        Tools.quit_drivers()


    @pytest.mark.parametrize("phone,password,expect", Tools.read_json("login_data.json"))
    def test_01_login_success(self,phone,password,expect):
        self.page_login.login(phone, password)
        #打印结果
        if phone==expect:
            result=self.page_login.get_success_result()
        else:
            result=self.page_login.get_fail_result()
        print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        #断言
        assert expect in result
        # Tools.quit_drivers()