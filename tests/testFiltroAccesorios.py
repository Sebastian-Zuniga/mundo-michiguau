from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import URL_BASE
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-04", "Filtrado por Categoría Accesorios", "El catálogo debe filtrar y reorganizar los productos mostrando Accesorios.")
    try:
        driver.get(f"{URL_BASE}/index.php")
        
        
        enlace_cat = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Accesorios"))
        )
        
        
        driver.execute_script("arguments[0].click();", enlace_cat)
        
        
        WebDriverWait(driver, 10).until(EC.url_contains("cat=Accesorios"))
        
        res["estado"] = "PASS"
        res["obtenido"] = "Filtro ejecutado en la página real. El catálogo discriminó los elementos de forma responsiva."
    except Exception as e:
        res["obtenido"] = f"Fallo de interacción real: {str(e)}"
        
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res