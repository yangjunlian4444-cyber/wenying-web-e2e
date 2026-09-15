#创建类
from papge.papge_register import PageRegister
from script import log
from tools import Tools



class TestRegister:

#前后置方法,打开浏览器和推出(关于方法的,不是类
    def setup_method(self):
        self.driver=Tools.get_drivers()
        self.page_register=PageRegister(self.driver)
        self.page_register.get_url()

    def teardown_method(self):
        Tools.quit_drivers()
#编写测试用例,成功和失败
#成功的测试用例
#打印结果和断言
    def test_01_register_success(self):
        self.page_register.register('18709060680', '123456yjl', '8888', '666666')
        #打印结果
        result=self.page_register.get_success_result()
        print(f"在注册结果:{result}")
        log.info(f"注册结果:{result}")
        #断言
        assert '注册成功' in result

#失败的测试用例
    def test_02_register_fail(self):
        self.page_register.register('18709060689', '123456yjl', '8888', '666666')
        #打印结果
        result=self.page_register.get_fail_result()
        print(f"在注册结果:{result}")
        log.info(f"注册结果:{result}")
        #断言
        assert '账号' in result


