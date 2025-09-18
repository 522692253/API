"""
driver.current_window_handle(); #获取当前操作窗口的句柄 --窗口唯一标识
driver.window_handles(); #获取所有打开的窗口句柄

# 打开新tab页 那么定位新的页面的元素 就需要进行窗口的切换
步骤一： 获取所有的窗口的句柄： 是一个列表
  - ['45548E3C78FD308A8F87C1AC65294EDF', '70D1C6FF2D267A1206151B0E9D53C5E0']
  - ['C54FEA12E73357BF13CB2E7448348538', 'A4DAA3086205E6F481284E453C57EAF6']
  - 每个tab页句柄是不重复  id唯一性 但是不能每次打开的都是固定 ，随机变化，不能写死的。
步骤一： 切换到指定的句柄

"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get('https://www.baidu.com')

#点击新闻链接 打开新闻的页面
driver.find_element(By.LINK_TEXT,"新闻").click()

# 打开新tab页 那么定位新的页面的元素 就需要进行窗口的切换
# 步骤一： 获取所有的窗口的句柄--列表
wins = driver.window_handles
print(wins)

# 步骤二：取值最新的窗口的句柄 索引取值wins[-1]  进行切换操作 switch to
driver.switch_to.window(wins[-1])

#在新闻对页面里输入文本
driver.find_element(By.ID,"ww").send_keys("周杰伦")



time.sleep(3)
driver.quit()


