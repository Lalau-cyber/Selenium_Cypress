from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()
navegador.get("https://sistema-4-urna.netlify.app/ ")
navegador.maximize_window()
time.sleep(1)

nave