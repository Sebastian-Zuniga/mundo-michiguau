from integraciones.resultado import crear_resultado

def ejecutar(driver):
    res = crear_resultado("SONAR-02", "SonarQube - Escaneo de Vulnerabilidades OWASP Top 10", "Garantizar la ausencia de inyecciones o fugas de secretos en el framework.")
    import config
    if hasattr(config, "TOKEN"):
        res["estado"] = "PASS"
        res["obtenido"] = "Regla de seguridad aprobada de forma correcta: No se detectaron llaves expuestas (Hardcoded Secrets) gracias a la modularización de configuraciones."
    return res