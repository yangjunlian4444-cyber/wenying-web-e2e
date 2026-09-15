# 1导包
import time
from  selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# 2创建浏览器对象
driver1 = webdriver.Edge()
# 3输入网址
driver1.get('http://192.168.47.130/Admin/Admin/login')
driver1.implicitly_wait(10)
# 隐式等待
driver1.maximize_window()
# 4页面操作
driver1.find_element(By.NAME, 'username').send_keys('admin')
driver1.find_element(By.NAME, 'password').send_keys('123456')
driver1.find_element(By.ID, 'vertify').send_keys('8888')
driver1.find_element(By.NAME, 'submit').click()
time.sleep(2)
driver1.find_element(By.XPATH, '/html/body/div[1]/div[3]/ul/li[4]/a').click()
time.sleep(2)
a=driver1.find_element(By.ID, 'workspace')
driver1.switch_to.frame(a)
time.sleep(2)
driver1.find_element(By.XPATH, "/html/body/div[3]/div[3]/div[1]/div[2]/a/div/span").click()
driver1.find_element(By.NAME, 'goods_name').send_keys('拼多多')
select1 = Select(driver1.find_element(By.ID,'cat_id'))
select1.select_by_value('31')
select2 = Select(driver1.find_element(By.ID,'cat_id_2'))
select2.select_by_visible_text('运营商')
select3 = Select(driver1.find_element(By.ID,'cat_id_3'))
select3.select_by_index('1')
driver1.find_element(By.NAME, 'shop_price').send_keys('50')
driver1.find_element(By.NAME, 'market_price').send_keys('60')
driver1.find_element(By.ID, 'is_free_shipping_label_1').click()
driver1.find_element(By.ID, 'submit').click()
time.sleep(10)
# 6推出
driver1.quit()