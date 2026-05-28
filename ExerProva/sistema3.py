from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()
navegador.get("https://sistema-3-estoque.netlify.app")
navegador.maximize_window()
time.sleep(1)


#1
navegador.find_element(By.ID, "nome-produto").send_keys("Pente de cabelo")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("2")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("cabelo")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("10.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)

###2
navegador.find_element(By.ID, "nome-produto").send_keys("gelatina")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("1")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("cabelo")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("22.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)

##3
navegador.find_element(By.ID, "nome-produto").send_keys("bola de futebol")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("1")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("esporte")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("400.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)

##4
navegador.find_element(By.ID, "nome-produto").send_keys("maniquim")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("2")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("loja")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("130.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)


#5
navegador.find_element(By.ID, "nome-produto").send_keys("computador")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("2")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("eletronicos")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("3000.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)


##6
navegador.find_element(By.ID, "nome-produto").send_keys("ratoeira")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("4")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("armadilha")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("10.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)


##7
navegador.find_element(By.ID, "nome-produto").send_keys("celular")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("2")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("eletronicos")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("2000.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)


#8
navegador.find_element(By.ID, "nome-produto").send_keys("esmalte")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("5")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("manicure")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("4.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)


##9
navegador.find_element(By.ID, "nome-produto").send_keys("garrafinha termica")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("2")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("garrafas")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("32.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)

##10
navegador.find_element(By.ID, "nome-produto").send_keys("Boca de lobo")
time.sleep(0.3)
navegador.find_element(By.ID, "quantidade-produto").send_keys("1")
time.sleep(0.3)
navegador.find_element(By.ID, "categoria-produto").send_keys("jardinagem")
time.sleep(0.3)
navegador.find_element(By.ID, "preco-produto").send_keys("50.00")
time.sleep(0.3)
navegador.find_element(By.ID, "btn-cadastrar").click()
time.sleep(2)
navegador.save_screenshot("print3.png")
time.sleep(1)