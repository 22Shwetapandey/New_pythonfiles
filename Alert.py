import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Alerts.html")
driver.maximize_window()
time.sleep(3)
driver.find_element(By.XPATH,'//button[@onclick="alertbox()"]').click()
time.sleep(2)
a=driver.switch_to.alert #define alert in variable
a.accept() #accept alert, clicking on OK
time.sleep(2)
driver.find_element(By.XPATH,'//a[@href="#CancelTab"]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//button[@onclick="confirmbox()"]').click()
time.sleep(1)
driver.switch_to.alert.dismiss()
time.sleep(2)
driver.find_element(By.XPATH,'//a[@href="#Textbox"]').click()
driver.find_element(By.XPATH,'//button[@onclick="promptbox()"]').click()
driver.switch_to.alert.send_keys("Shweta")
a.accept()
time.sleep(2)
