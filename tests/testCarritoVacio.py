from selenium.webdriver.common.by import By
from config import URL_BASE
from integraciones.acciones import abrir, existe
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-05", "Estado Base de Carrito de Compras", "El indicador del carro debe iniciar con valor cero (0) de forma predeterminada.")
    try:
        abrir(driver, f"{URL_BASE}/index.php")
        if existe(driver, By.XPATH, "//a[contains(., 'Carrito (0)')]"):
            res["estado"] = "PASS"
            res["obtenido"] = "Se validó la inexistencia de productos persistentes al iniciar la navegación."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res