# Don't forget to import the Selenium WebDriver package
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window() # Full screen mode

driver.get('https://google.com/')