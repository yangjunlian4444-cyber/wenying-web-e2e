from conftest import browser
from papge.papge_login import PageLogin
from script import log
from tools import Tools


class TestLogin:
    def test_01_login_success(self, a_login):
        #准备数据
        # driver=Tools.get_drivers()
        #
        # page_login=PageLogin(driver)
        # # 调用方法
        # page_login.get_url()
        a_login.login('16662626689', '123456yjl')
        #打印结果
        result=a_login.get_success_result()
        print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        #断言
        assert '16662626689' == result
        # Tools.quit_drivers()


    def test_02_login_fail(self, a_login):
        #准备数据
        # driver=Tools.get_drivers()
        #
        # page_login=PageLogin(driver)
        # # 调用方法
        # page_login.get_url()
        a_login.login('16662626689', '12345678yjl')
        #打印结果
        result=a_login.get_fail_result()
        print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        #断言
        assert '密码错误' in result
        # Tools.quit_drivers()


    def test_03_login_fail(self, a_login):
        #准备数据
        # driver=Tools.get_drivers()
        #
        # page_login=PageLogin(driver)
        # # 调用方法
        # page_login.get_url()
        a_login.login('16662626689', '')
        #打印结果
        result=a_login.get_fail_result()
        print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        #断言
        assert '密码不能为空' in result
        # Tools.quit_drivers()