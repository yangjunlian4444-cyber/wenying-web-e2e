import pytest

from papge.papge_login import PageLogin
from script import log
from tools import Tools


class TestLogin:




    @pytest.mark.parametrize("phone,password,expect", Tools.read_json("login_data.json"))
    def test_01_login_success(self,phone,password,expect,a_login):
        a_login.login(phone, password)
        #打印结果
        if phone==expect:
            result=a_login.get_success_result()
        else:
            result=a_login.get_fail_result()
        print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        #断言
        assert expect in result
        # Tools.quit_drivers()