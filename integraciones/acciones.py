from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def abrir(driver, url):
    driver.get(url)

def escribir(driver, by, selector, texto):
    elemento = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((by, selector)))
    elemento.clear()
    elemento.send_keys(texto)

def click(driver, by, selector):
    elemento = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((by, selector)))
    elemento.click()

def existe(driver, by, selector):
    try:
        WebDriverWait(driver, 4).until(
            EC.visibility_of_element_located((by, selector))
        )
        return True
    except Exception:  
        return False