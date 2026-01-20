import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
time.sleep(5)
driver.find_element(By.XPATH, '//input[@placeholder="Username"]').send_keys("Admin")
time.sleep(3)
driver.find_element(By.XPATH, '//input[@placeholder="Password"]').send_keys("admin123")
time.sleep(3)
driver.find_element(By.XPATH, '//button[@type="submit"]').click()
time.sleep(3)
driver.back()
time.sleep(3)
driver.forward()
time.sleep(3)
driver.refresh() #used when some web element is not loaded properly
time.sleep(5)