import sys
from navegador import iniciar_navegador, cerrar_navegador
from integraciones.integracionMantis import enviar_resultado


from tests import (
    testLogoHome, testLoginVacio, testBusquedaSinResultados, testFiltroAccesorios,
    testCarritoVacio, testAgregarAlimento, testFooterChile, testEnlaceRegistro,
    testSonarComplexity, testSonarOwasp
)

def main():
    print("================================================================")
    print(" INICIANDO AUTOMATIZACIÓN DE PRUEBAS Fresh Suite: MUNDO MICHI GUAU ")
    print("================================================================")
    
    driver = iniciar_navegador()
    suite_pruebas = [
        testLogoHome, testLoginVacio, testBusquedaSinResultados, testFiltroAccesorios,
        testCarritoVacio, testAgregarAlimento, testFooterChile, testEnlaceRegistro,
        testSonarComplexity, testSonarOwasp
    ]
    
    resultados_totales = []

    for index, modulo in enumerate(suite_pruebas, start=1):
        nombre_test = modulo.__name__.split('.')[-1]
        print(f"[{index}/10] Ejecutando: {nombre_test}...")
        try:
            resultado_caso = modulo.ejecutar(driver)
            resultados_totales.append(resultado_caso)
            enviar_resultado(resultado_caso)
        except Exception as e:
            print(f"Error crítico en el módulo {nombre_test}: {e}")

    cerrar_navegador(driver)

    print("\n======================= RESUMEN DE LA SUITE =======================")
    aprobados = 0
    for r in resultados_totales:
        print(f"| {r['caso']} | {r['nombre']:<45} | ESTADO: {r['estado']} |")
        if r['estado'] == "PASS":
            aprobados += 1
    print("===================================================================")
    print(f"Pruebas Totales: {len(resultados_totales)} | Pasaron: {aprobados} | Fallaron: {len(resultados_totales)-aprobados}")
    
    if aprobados != len(suite_pruebas):
        sys.exit(1)

if __name__ == "__main__":
    main()