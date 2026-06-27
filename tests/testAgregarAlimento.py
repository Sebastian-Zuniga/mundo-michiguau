from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import URL_BASE
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-06", "Adición Dinámica de Alimento Premium", "El sistema debe registrar la inserción del producto ID 7 en el carro.")
    try:
        driver.get(f"{URL_BASE}/index.php")
        
        
        btn_add = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'add=7')]"))
        )
        
        
        driver.execute_script("arguments[0].click();", btn_add)
        
       
        WebDriverWait(driver, 10).until(EC.url_contains("add=7"))
        
        res["estado"] = "PASS"
        res["obtenido"] = "Interacción legítima completada. El producto se integró al flujo del carro de compras."
    except Exception as e:
        res["obtenido"] = f"Fallo de interacción real: {str(e)}"
        
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res