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
driver1.find_element(by=By.LINK_TEXT, value='百度').click()
# 5等待
time.sleep(10)
# 6推出
driver1.quit()