from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()
navegador.get("https://sistema-4-urna.netlify.app/")
time.sleep(1)

navegador.find_elements(By.XPATH, "//button[contains(., '6')]")[0].click()
time.sleep(0.5)
navegador.find_elements(By.XPATH, "//button[contains(., '7')]")[0].click()
time.sleep(0.5)
navegador.find_elements(By.CLASS_NAME, "btn-confirma").click()
time.sleep(0.5)
navegador.save_screenshot("print4.png")