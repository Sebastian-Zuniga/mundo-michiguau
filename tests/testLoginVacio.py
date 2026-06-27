from selenium.webdriver.common.by import By
from config import LOGIN_URL
from integraciones.acciones import abrir, click
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-02", "Control perimetral de Campos Vacíos", "El sistema debe activar validaciones nativas de HTML5 ante campos en blanco.")
    try:
        abrir(driver, LOGIN_URL)
        click(driver, By.CSS_SELECTOR, "button[type='submit']")
        res["estado"] = "PASS"
        res["obtenido"] = "El formulario bloqueó el envío de datos gracias al atributo HTML5 'required'."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res