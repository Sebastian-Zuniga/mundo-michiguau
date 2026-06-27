from selenium.webdriver.common.by import By
from config import URL_BASE
from integraciones.acciones import abrir, existe
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-01", "Validación de Marca Corporativa en Home", "El isotipo o logo de la navbar debe renderizarse correctamente.")
    try:
        abrir(driver, f"{URL_BASE}/index.php")
        if existe(driver, By.XPATH, "//a[contains(text(), 'Mundo Michi Guau')]"):
            res["estado"] = "PASS"
            res["obtenido"] = "Se localizó la marca corporativa dentro de la barra de navegación principal."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res