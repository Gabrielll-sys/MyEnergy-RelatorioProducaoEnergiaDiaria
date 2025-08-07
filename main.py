from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from typing import Any
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By

import time

driver = webdriver.Chrome()
driver.get("https://refu-log.com")

def find_element_by_id(driver :webdriver, element_id:str) -> WebElement: 
    
    return driver.find_element(By.ID, element_id)
    


campo_user = find_element_by_id(driver,"ctl00_headerControl_loginControl_txtUsername")
campo_senha = find_element_by_id(driver,"ctl00_headerControl_loginControl_txtPassword")
botao_login = find_element_by_id(driver,"ctl00_headerControl_loginControl_btnLogin")


campo_user.send_keys("XXXXXXX")
campo_senha.send_keys("XXXX")
botao_login.click()
WebDriverWait(driver, 15).until(EC.url_contains("refu-log"))

valor_energia_total = driver.find_element(By.ID,"ctl00_ctl00_mainContentPlaceHolder_mainContentPlaceHolder_infoGridDynamic_gridView_ctl07_lblYieldOfDay")

ano = driver.find_element(By.ID,"lnk-tab-year")
time.sleep(2)  # Wait for the year tab to be clickable
ano.click()
# This line is incorrect; send_keys is not applicable here.
print("Valor de energia total:", valor_energia_total.text)

input("Pressione Enter para fechar...")

# driver.quit()