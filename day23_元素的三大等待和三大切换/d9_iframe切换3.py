"""
* 第一种：通过iframe元素的name或者id属性切换： 【QQ空间案例】
    * driver.switch_to.frame("login_frame")
    * 注意： 如果id是变化的，也是不可以用于定位的，要换定位方法进行定位； 如何确认是变化的，有数字+刷新确认。| 没有id和name属性，也需要换方法定位并切换。
* 第二种：识别你要操作的元素是不是在iframe当中 【126.com案例】
 - 属性值是一串随机数字的 大概率是变化的 这种变化的属性不能用来做定位。
 - iframe的id是变化的 所以不能直接用id切换iframe

如果页面里有多层子页面 那么需要一层一层的切换
- 梳理清楚页面有几层iframe

退出iframe
切到子页面里，有时候需要退回到主页面里定位，就需要退出iframe：
* driver.switch_to.default_content() --- 跳出iframe，回到默认的html当中。如果有多层页面嵌套，一下回到最外层页面。
* driver.switch_to.parent_frame() ： 回到父级页面中，只能一级一级的跳出
* 注意：一个主页面可能会存在多个iframe子页面，要进去另外一个iframe，就需要先退出 再进去另外一个。

"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
driver.get('https://mail.qq.com/')

# 有第一层的frame 先切换 --通过元素定位切换
frame_ele = driver.find_element(By.XPATH,'//iframe[@class="QQMailSdkTool_login_loginBox_qq_iframe"]')
driver.switch_to.frame(frame_ele)

# 第二层：发现还有frame页面 先进行切换  --通过id切换
driver.switch_to.frame("ptlogin_iframe")


#切换完成之后 在子页面里建元素的定位和操作
ele_loc = (By.ID,'switcher_plogin')
WebDriverWait(driver,8,0.5).until(EC.element_to_be_clickable(ele_loc)).click()
driver.find_element(By.ID,'u').send_keys("1121212")



# 如果要对原始页面间元素操作
# driver.switch_to.default_content()  #直接退到最外层
driver.switch_to.parent_frame() #退到上层frame页面
driver.switch_to.parent_frame() #退到上层frame页面

driver.find_element(By.LINK_TEXT,"基本版").click()

time.sleep(3)
driver.quit()


