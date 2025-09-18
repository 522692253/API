"""
1、time.sleep() : 强制等待
2.1 隐性等待： driver.implicitly_wait(超时时长-秒)
* 条件：等待一个元素被找到。 找元素都是从html当中去找。find_element,在html当中是存在的。
* 特征：在一个浏览器会话当中只需要被调用一次，所有的find_element都可以应用。
    - 会话： 启动一个浏览器 后续浏览器的操作都是基于这个会话来做的。
* 如果超时时长以内没有找着元素，就会抛异常： NosuchElementException的找不到元素的异常。
* 优点：全局应用，它适用于WebDriver会话期间中所有查找的Web元素（通过findelement方法）
* 缺点：它只支持单一条件：元素存在；只能等待元素存在，不能适用条件更复杂的情况，如：元素可点击、元素可见

在自动化测试框架里隐式等待用的不多。原因是支持的条件太少了。


"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
# 隐式等待 ： 最长等待10s
driver.implicitly_wait(10)

driver.get('https://www.baidu.com')
driver.find_element(By.ID,'kw').send_keys('柠檬班')
driver.find_element(By.ID,'su').click()


driver.find_element(By.XPATH,'//a[contains(text(),"腾讯课堂官网")]').click()


time.sleep(3)
driver.quit()


"""
当页面发生了变化，那么页面的加载速度很可能跟不上代码的执行速度，就会找不到元素 报错。 -- no such element:
- 此时，一定在代码里加等待。

确认元素定位表达式是正确的【浏览器F12搜索唯一能搜到的】，代码执行报错：其中一个常见的原因 没有加等待。

"""