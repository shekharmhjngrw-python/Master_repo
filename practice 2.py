from selenium import webdriver

driver = webdriver.Chrome()
driver.get("http://www.python.org")
time.sleep(5)
driver.close()