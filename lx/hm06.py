# 1导包
import time

from fontTools.subset.svg import xpath
from lxml import etree
from  selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from xlrd.formatting import handle_xf

# 2创建浏览器对象
driver1 = webdriver.Edge()
# 3输入网址
driver1.get('http://121.43.169.97:8081/')
# 4操作
driver1.find_element(By.LINK_TEXT, '有奖注册').click()
driver1.find_element(By.ID, 'phone').send_keys('16662626689')
driver1.find_element(By.ID, 'password').send_keys('123456yjl')
driver1.find_element(By.ID, 'verifycode').send_keys('8888')
driver1.find_element(By.ID, 'get_phone_code').click()
time.sleep(2)
driver1.find_element(By.ID, 'phone_code').send_keys('666666')
driver1.find_element(By.CLASS_NAME, 'lg-btn').click()
time.sleep(2)
result=driver1.find_element(By.XPATH, '//*[@id="step3"]/div/div/h1').text
print(result)
# 资金托管练习
# 显示等待
ele1=WebDriverWait(driver1, 10).until(lambda el: el.find_element(By.CSS_SELECTOR, '#step3 > div > div > div > div > a'))
ele1.click()  # 显示等待
# 显示等待
ele2=WebDriverWait(driver1, 10).until(lambda el: el.find_element(By.NAME, 'realname'))
ele2.send_keys('张三')
driver1.find_element(By.NAME, 'card_id').send_keys('44011190047123153X')
driver1.find_element(By.CSS_SELECTOR, '#safeName > div:nth-child(5) > div > input').click()
ele3=WebDriverWait(driver1, 10).until(lambda el: el.find_element(By.CSS_SELECTOR, '#successForm > input'))
ele3.click()  # 显示等待
# 切换窗口
time.sleep(2)
handles=driver1.window_handles
driver1.switch_to.window(driver1.window_handles[1])
ele4=WebDriverWait(driver1, 10).until(lambda el: el.find_element(By.CSS_SELECTOR, 'body'))
result=ele4.text  # 显示等待
print(result)
assert 'OK' in result
# 5等待
time.sleep(2)
# 6推出
driver1.quit()