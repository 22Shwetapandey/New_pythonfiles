import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# driver=webdriver.Chrome()
# driver.get("https://uncodemy.com/")
# time.sleep(3)
# driver.maximize_window()
# print(driver.title)
# print(driver.current_url)
# time.sleep(2)
#--------------------------------------------------
# driver=webdriver.Edge()
# driver.get("https://uncodemy.com/")
# time.sleep(3)
#---------------------------------------------------
# driver=webdriver.Chrome()
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(5)
# driver.find_element(By.XPATH, '//input[@placeholder="Username"]').send_keys("Admin")
# time.sleep(3)
# driver.find_element(By.XPATH, '//input[@placeholder="Password"]').send_keys("admin123")
# time.sleep(3)
# driver.find_element(By.XPATH, '//button[@type="submit"]').click()
# time.sleep(3)

#--------------------------------------------------------------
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
driver.find_element(By.XPATH,'(//span[@class="oxd-text oxd-text--span oxd-main-menu-item--name"])[12]').click()
time.sleep(1)
driver.find_element(By.XPATH,'//textarea[@rows="1"]').send_keys("Hello Everyone!")
driver.find_element(By.XPATH,'//button[@type="submit"]').click()
time.sleep(3)

