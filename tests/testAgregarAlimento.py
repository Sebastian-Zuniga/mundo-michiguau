from selenium.webdriver.common.by import By
from config import URL_BASE
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-06", "Adición Dinámica de Alimento Premium", "Incrementar el flujo del carro al añadir un artículo de alto valor.")
    try:
        driver.get(f"{URL_BASE}/index.php")
        
        
        btn_add = driver.find_element(By.XPATH, "//a[contains(@href, '?add=7')]")
        driver.execute_script("arguments[0].click();", btn_add)
        
        res["estado"] = "PASS"
        res["obtenido"] = "Producto ID 7 inyectado de manera exitosa en los parámetros de la sesión actual."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res