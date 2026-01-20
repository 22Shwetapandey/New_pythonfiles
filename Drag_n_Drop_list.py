import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.get("https://www.globalsqa.com/demo-site/draganddrop/#google_vignette")
driver.maximize_window()
time.sleep(3)
#storing the Xpath of frame in a variable f
f=driver.find_element(By.XPATH, '(//iframe[@class="demo-frame"])[1]')
# driver switch to frame
driver.switch_to.frame(f)
#creating list with Xpath of all the images to be dragged and dropped
l=['//img[@src="images/high_tatras_min.jpg"]','//img[@alt="Planning the ascent"]','//img[@alt="On top of Kozi kopka"]','//img[@alt="The chalet at the Green mountain lake"]']
trash= driver.find_element(By.XPATH, '//div[@id="trash"]')
actions = ActionChains(driver)
for i in l:
    c=driver.find_element(By.XPATH, i)
    actions.drag_and_drop(c, trash).perform()
time.sleep(5)


