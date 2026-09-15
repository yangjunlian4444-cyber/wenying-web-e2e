import json
import logging
import time

from selenium import webdriver

from config import PATH
from logging import handlers


class Tools:
    driver=None
    # 驱动属性
    @classmethod
    def get_drivers(cls):
        if cls.driver is  None:
            cls.driver = webdriver.Edge()
            cls.driver.maximize_window()
            cls.driver.implicitly_wait(10)
            return cls.driver

    @classmethod
    def quit_drivers(cls):
        if cls.driver:
            time.sleep(2)
            cls.driver.quit()
            cls.driver = None
    def read_json(file_name):
        """
        读取JSON文件并转换为格式为 [(), (), ...] 的列表
        :param file_name: json文件名
        :return: 列表
        """
        data = []
        file_path = PATH + "/data/" + file_name
        with open(file_path, mode='r', encoding='utf-8') as f:
            # 读取JSON文件并解析为Python对象
            tmp = json.load(f)
            for i in tmp:
                a = tuple(i.values())
                data.append(a)
            # 返回列表
            return data


class GetLog:
    # 日志器
    __log = None

    @classmethod
    def get_log(cls):
        if cls.__log is None:
            # 获取日志器
            cls.__log = logging.getLogger()
            # 设置入口级别
            cls.__log.setLevel(logging.INFO)
            # 获取处理器
            filename = PATH + "/log/" + "web.log"
            tf = logging.handlers.TimedRotatingFileHandler(filename=filename,  # 日志文件名
                                                           when="midnight",  # 日志归档时间
                                                           interval=1,  # 每天归档一次
                                                           backupCount=3,  # 保留3天日志
                                                           encoding="utf-8")  # 日志编码格式
            # 获取格式器
            fmt = "%(asctime)s %(levelname)s [%(filename)s(%(funcName)s:%(lineno)d)] - %(message)s"
            fm = logging.Formatter(fmt)
            # 将格式器添加到处理器
            tf.setFormatter(fm)
            # 将处理器添加到日志器
            cls.__log.addHandler(tf)
        # 返回日志器
        return cls.__log







if __name__ == '__main__':
    print(Tools.read_json("login_data.json"))
