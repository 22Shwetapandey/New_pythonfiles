import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.demoblaze.com/index.html")
driver.maximize_window()
time.sleep(5)

#First time user signup
driver.find_element(By.XPATH,'//a[@id="login2"]').click()
time.sleep(3)
#Enter Login details
driver.find_element(By.XPATH,'//input[@id="loginusername"]').send_keys("Test_user05")
driver.find_element(By.XPATH,'//input[@id="loginpassword"]').send_keys("test@123")
time.sleep(2)
driver.find_element(By.XPATH,'//button[@onclick="logIn()"]').click()
time.sleep(5)
#Product add in cart
driver.find_element(By.XPATH,'//a[@href="prod.html?idp_=1"]').click()
time.sleep(5)
driver.find_element(By.XPATH,'//a[@onclick="addToCart(1)"]').click()
time.sleep(2)
#alert
driver.switch_to.alert.accept() #accepting alert
time.sleep(3)
driver.find_element(By.XPATH,'//a[@id="cartur"]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//button[@data-target="#orderModal"]').click()
time.sleep(3)
driver.find_element(By.XPATH,'//input[@id="name"]').send_keys("Shweta")
driver.find_element(By.XPATH,'//input[@id="country"]').send_keys("US")
driver.find_element(By.XPATH,'//input[@id="city"]').send_keys("Boston")
driver.find_element(By.XPATH,'//input[@id="card"]').send_keys("34797652134598")
driver.find_element(By.XPATH,'//input[@id="month"]').send_keys("08")
driver.find_element(By.XPATH,'//input[@id="year"]').send_keys(2027)
driver.find_element(By.XPATH,'//button[@onclick="purchaseOrder()"]').click()
time.sleep(5)
driver.find_element(By.XPATH,'(//button[@class="confirm btn btn-lg btn-primary"])[1]')
time.sleep(2)



