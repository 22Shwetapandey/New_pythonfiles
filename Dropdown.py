import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
# driver.get("https://uncodemy.com/")
# driver.maximize_window()
# time.sleep(3)
# categories= driver.find_element(By.XPATH, '//span[@id="categoriesBtn"]')
# time.sleep(5)
# action=ActionChains(driver) #it will be defined only once
# action.move_to_element(categories).perform()
# time.sleep(3)
# st=driver.find_element(By.XPATH, '(//menuitem[@label="settings"])[3]')
# action.move_to_element(st).perform()
# time.sleep(5)
# driver.find_element(By.XPATH,'//a[@href="/course/automation-testing-course-in-noida"]').click()
#----------------------------------------------------------------------------------------------------

driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()
time.sleep(3)
driver.find_element(By.XPATH, '//div[@id="msdd"]').click()
driver.find_element(By.XPATH,'(//a[@class="ui-corner-all"])[8]').click()
#action= ActionChains(driver)
#action.move_to_element(d).perform()
time.sleep(3)

