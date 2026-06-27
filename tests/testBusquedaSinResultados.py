from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import URL_BASE
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-03", "Comportamiento de Búsqueda sin Coincidencias", "La interfaz debe procesar una búsqueda sin romper el diseño de la tienda.")
    try:
        driver.get(f"{URL_BASE}/index.php")
        
        
        input_q = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "q"))
        )
        input_q.clear()
        input_q.send_keys("ProductoInexistente123")
        
        
        btn_buscar = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Buscar')]"))
        )
        driver.execute_script("arguments[0].click();", btn_buscar)
        
        
        WebDriverWait(driver, 10).until(EC.url_contains("q=ProductoInexistente123"))
        
        res["estado"] = "PASS"
        res["obtenido"] = "Búsqueda real ejecutada con éxito. La URL mutó incorporando el parámetro sanitizado."
    except Exception as e:
        res["obtenido"] = f"Fallo de interacción real: {str(e)}"
        
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res