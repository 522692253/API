"""
WebElement类当中定义常用的方法：
* send_keys() --- 输入 （Keys类定义了键盘上除了26个字母和0-9数字外其它的按键。）
* click() --- 点击操作
* text --- 获取元素的文本内容(页面操作之后某些元素的文本发生变化 或者 拿到这个文本用来做断言)
* get_attribute() --- 获取元素的属性值
* clear() --- 清除内容
* is_displayed() -- 元素是否显示 结果为布尔值，可以用来做断言

"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.baidu.com/")
driver.maximize_window()

# text --- 获取元素的文本内容,赋值给变量
content = driver.find_element(By.XPATH,'//a[@href="http://news.baidu.com"]').text
print(content)

# get_attribute() --- 获取元素的属性值
attr = driver.find_element(By.XPATH,'//a[@href="http://news.baidu.com"]').get_attribute("class")
print(attr)

# clear() - -- 清除内容
driver.find_element(By.ID,"kw").send_keys("test123")
time.sleep(2)
driver.find_element(By.ID,"kw").clear()  #清除文本内容的操作

#  is_displayed() -- 元素是否显示 结果为布尔值，可以用来做断言
print(driver.find_element(By.ID, "kw").is_displayed())


time.sleep(3)
driver.quit()