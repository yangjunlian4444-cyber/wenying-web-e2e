# 1导包
import time
from  selenium import webdriver
from selenium.webdriver.common.by import By

# 2创建浏览器对象
driver1 = webdriver.Chrome()
# 3输入网址
driver1.get('http://121.43.169.97:8848/pageA.html')
# 4页面操作
# 输入
# 点击
a=driver1.find_element(by=By.CSS_SELECTOR, value='body > div > fieldset > form > p:nth-child(4) > input')
a.send_keys('123456')
# 5等待
time.sleep(10)
# 6推出
driver1.quit()


