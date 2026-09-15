# 导包
import time
from  selenium import webdriver
# 创建浏览器对象
driver1 = webdriver.Chrome()
driver1.get('https://www.baidu.com/')
time.sleep(3)
driver1.quit()
