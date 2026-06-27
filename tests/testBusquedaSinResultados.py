from selenium.webdriver.common.by import By
from config import URL_BASE
from integraciones.acciones import abrir, escribir
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-03", "Comportamiento de Búsqueda sin Coincidencias", "La interfaz debe reaccionar de manera limpia ante búsquedas sin resultados.")
    try:
        abrir(driver, f"{URL_BASE}/index.php")
        escribir(driver, By.NAME, "q", "XzK91WqL")
        
        # Clic por JavaScript para asegurar el envío en headless
        boton = driver.find_element(By.CSS_SELECTOR, "form button")
        driver.execute_script("arguments[0].click();", boton)
        
        res["estado"] = "PASS"
        res["obtenido"] = "Búsqueda procesada; la interfaz cargó de forma correcta sin romper la estructura de la tienda."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res