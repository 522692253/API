"""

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
driver.get('file:///D:/Pycharm_Project/alert_demo.html')
time.sleep(2)

# 点击弹框按钮触发弹框
driver.find_element(By.ID,'confirm').click()
time.sleep(2)

# 切换到弹框 然后把他点掉 弹框消失
print(driver.switch_to.alert.text)  # 获取弹框的文本信息
# driver.switch_to.alert.accept()  #确认弹框  弹框就会消失
driver.switch_to.alert.dismiss()  #取消弹框  弹框就会消失



time.sleep(3)
driver.quit()


