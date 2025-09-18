"""
* 第一种：通过iframe元素的name或者id属性切换： 【QQ空间案例】
    * driver.switch_to.frame("login_frame")
    * 注意： 如果id是变化的，也是不可以用于定位的，要换定位方法进行定位； 如何确认是变化的，有数字+刷新确认。| 没有id和name属性，也需要换方法定位并切换。
* 第二种：识别你要操作的元素是不是在iframe当中 【126.com案例】

"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()


driver.get('https://qzone.qq.com/')


# 发现有iframe子页面： 有id属性 直接切换
driver.switch_to.frame("login_frame")

#切换完成之后 在子页面里建元素的定位和操作
ele_loc = (By.ID,"switcher_plogin")
WebDriverWait(driver,10,0.5).until(EC.element_to_be_clickable(ele_loc)).click()

# 在新页面里继续页面操作
driver.find_element(By.ID,"u").send_keys("17281728")



time.sleep(3)
driver.quit()


