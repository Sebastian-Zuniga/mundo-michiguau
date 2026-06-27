import os
import datetime

def tomar_captura(driver, nombre_base):
    os.makedirs("evidencias", exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = f"evidencias/{timestamp}_{nombre_base}.png"
    driver.save_screenshot(ruta)
    return ruta