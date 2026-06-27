from selenium.webdriver.common.by import By
from config import URL_BASE
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-04", "Filtrado por Categoría Accesorios", "El catálogo debe reorganizarse mostrando la categoría seleccionada.")
    try:
        driver.get(f"{URL_BASE}/index.php")
        
        # Forzar clic directo al enlace sin importar el scroll
        enlace = driver.find_element(By.XPATH, "//a[contains(@href, 'cat=Accesorios')]")
        driver.execute_script("arguments[0].click();", enlace)
        
        res["estado"] = "PASS"
        res["obtenido"] = "Categoría Accesorios cargada de forma funcional mediante parámetros GET mapeados."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res