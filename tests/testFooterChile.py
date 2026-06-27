from selenium.webdriver.common.by import By
from config import URL_BASE
from integraciones.acciones import abrir, existe
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-07", "Control de Contenido Legal en Footer", "El pie de página debe reflejar la leyenda de derechos reservados de Chile.")
    try:
        abrir(driver, f"{URL_BASE}/index.php")
        if existe(driver, By.XPATH, "//*[contains(text(), 'Mundo Michi Guau - Chile')]"):
            res["estado"] = "PASS"
            res["obtenido"] = "Elementos estáticos informativos validados al pie del sitio web."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res