"""
查找元素的方法两个：
* find_element --- 在页面当中找到匹配的第一个元素。返回的WebElement对象 【就算元素定位的表达式不唯一，也会返回找到第一个元素】
    * 如果元素表达式能唯一尽量唯一，如果实在没有办法找到唯一的 你也可以使用这个不唯一方法 找到第一个元素。
* find_elements --- 在页面当中，找到匹配的所有元素。返回的列表。列表当中每个成员都是WebElement对象
 --万不得已的时候可以用，基本上很少用。
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.baidu.com/")
driver.maximize_window()

# text --- 获取元素的文本内容,赋值给变量
# print(driver.find_element(By.XPATH, '//div[@id="s-top-left"]/a').text)
eles = driver.find_elements(By.XPATH, '//div[@id="s-top-left"]/a')
# 返回了一个9个元素对象的列表  如果要获取每个元素的文本  for循环遍历
for ele in eles:
    print(ele.text)




time.sleep(3)
driver.quit()