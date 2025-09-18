"""

//*[@id="4"]/div/div[1]/h3/a
- 这个定位的方法不推荐使用： 后面一串相当于绝对路径
- 相对路径： 属性+文本+标签 +层级定位+轴定位
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get('https://www.baidu.com')
driver.find_element(By.ID,'kw').send_keys('柠檬班')
driver.find_element(By.ID,'su').click()

# 页面发生切换： 代码等等页面加载完成再执行
time.sleep(1)
driver.find_element(By.XPATH,'//a[contains(text(),"腾讯课堂官网")]').click()


time.sleep(3)
driver.quit()


"""
当页面发生了变化，那么页面的加载速度很可能跟不上代码的执行速度，就会找不到元素 报错。 -- no such element:
- 此时，一定在代码里加等待。

确认元素定位表达式是正确的【浏览器F12搜索唯一能搜到的】，代码执行报错：其中一个常见的原因 没有加等待。

"""