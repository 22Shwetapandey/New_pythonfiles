import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from Selenium.Alert import driver

driver.get("https://www.globalsqa.com/demo-site/draganddrop/#google_vignette")
driver.maximize_window()
time.sleep(3)
f= driver.find_element(By.XPATH, '(//iframe[@class="demo-frame"])[1]')
driver.switch_to.frame(f)
img1= driver.find_element(By.XPATH, '//img[@src="images/high_tatras_min.jpg"]')
time.sleep(3)
trash = driver.find_element(By.XPATH, '//div[@id="trash"]')
actions = ActionChains(driver)
actions.drag_and_drop(img1, trash).perform()
time.sleep(5)

