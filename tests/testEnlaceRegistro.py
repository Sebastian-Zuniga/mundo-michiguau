from selenium.webdriver.common.by import By
from config import LOGIN_URL
from integraciones.acciones import abrir, click
from integraciones.resultado import crear_resultado
from integraciones.capturas import tomar_captura

def ejecutar(driver):
    res = crear_resultado("AUT-TC-08", "Hipervínculo Cruzado de Registro", "El enlace interno en el login debe redirigir al formulario de alta de cuentas.")
    try:
        abrir(driver, LOGIN_URL)
        click(driver, By.XPATH, "//a[contains(@href, 'registro.php')]")
        if "registro.php" in driver.current_url:
            res["estado"] = "PASS"
            res["obtenido"] = "Redirección fluida y exitosa hacia el formulario de nuevos clientes."
    except Exception as e:
        res["obtenido"] = str(e)
    res["captura"] = tomar_captura(driver, f"{res['caso']}_{res['estado']}")
    return res