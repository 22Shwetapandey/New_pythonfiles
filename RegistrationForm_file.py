import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait #need to study about this
from selenium.webdriver.support import expected_conditions as EC #need to study about this

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()

wait = WebDriverWait(driver, 10) #need to study about this

driver.find_element(By.XPATH, '//input[@placeholder="First Name"]').send_keys("John")
driver.find_element(By.XPATH, '//input[@placeholder="Last Name"]').send_keys("Doe")
driver.find_element(By.XPATH, '//textarea[@ng-model="Adress"]').send_keys("Dummy Address-12345")
driver.find_element(By.XPATH, '//input[@ng-model="EmailAdress"]').send_keys("Johndoe@gmail.com")
driver.find_element(By.XPATH, '//input[@ng-model="Phone"]').send_keys("8723498654")

# WAIT FOR FeMale RADIO BUTTON
element = wait.until(EC.presence_of_element_located((By.XPATH, '//input[@value="FeMale"]'))) #study

# SCROLL
driver.execute_script("arguments[0].scrollIntoView();", element) #study

# Continue actions
element.click()
driver.find_element(By.ID, 'checkbox3').click()
driver.find_element(By.ID, 'firstpassword').send_keys("Password")
driver.find_element(By.ID, 'secondpassword').send_keys("Password")
#driver.find_element(By.XPATH, '//button[@type="submit"]').click()
submit_btn = driver.find_element(By.ID, "submitbtn") #need to study
driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
time.sleep(1)
submit_btn.click()#study
time.sleep(3)
#driver.find_element(By.ID, 'Button1').click()
#time.sleep(3)
