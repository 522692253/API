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

2.2 显性等待
注意：条件的参数必须要是元组或者列表的类型的：（元素定位的方法，元素定位表达式）
* WebDriverWait(driver, 超时时间, 轮询周期默认0.5).until(条件) 直到条件成立 ---- 用这个
* WebDriverWait(driver, 超时时间, 轮询周期默认0.5).until_not(条件) 直到条件不成立 -用的少
* 局部生效，哪里需要等待哪里就要调用，生效只有一次。
* 如果超时时长以内没有找着元素，就会抛异常： TimeoutException，超时异常
* 优点：可以设置更加丰富的特定条件 更加灵活
* 缺点：仅对指定的元素生效，代码略复杂 【但是后面框架封装之后 封装一次 后面调用】


"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

driver.get('https://www.baidu.com')

# 显性等待
ele_loc_input = (By.ID,'kw')
WebDriverWait(driver,10,0.5).until(EC.visibility_of_element_located(ele_loc_input)).send_keys("柠檬班")
time.sleep(2)
# 显性等待
ele_loc_button = (By.ID,'su')
WebDriverWait(driver,10,0.5).until(EC.element_to_be_clickable(ele_loc_button)).click()

time.sleep(2)

# 显性等待
ele_loc = (By.XPATH,'//a[contains(text(),"腾讯课堂官网")]')
WebDriverWait(driver,10,0.5).until(EC.element_to_be_clickable(ele_loc)).click()


time.sleep(3)
driver.quit()


"""
当页面发生了变化，那么页面的加载速度很可能跟不上代码的执行速度，就会找不到元素 报错。 -- no such element:
- 此时，一定在代码里加等待。

确认元素定位表达式是正确的【浏览器F12搜索唯一能搜到的】，代码执行报错：其中一个常见的原因 没有加等待。

"""