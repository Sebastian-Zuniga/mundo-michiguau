import requests
import os
from config import TOKEN, API_URL, PROJECT_NAME, CATEGORY

def enviar_resultado(resultado):
    headers = {
        "Authorization": TOKEN,
        "Content-Type": "application/json"
    }

    payload = {
        "summary": f"[{resultado['estado']}] {resultado['caso']} - {resultado['nombre']}",
        "description": f"Caso de prueba ejecutado automáticamente.\n\nResultado Esperado:\n{resultado['esperado']}\n\nResultado Obtenido:\n{resultado['obtenido']}",
        "project": {"name": PROJECT_NAME},
        "category": {"name": CATEGORY},
        "custom_fields": [
            {"field": {"name": "Resultado Esperado"}, "value": resultado["esperado"]},
            
            # CONFIGURACIÓN CORRECTA: Con el espacio al final que exige tu servidor
            {"field": {"name": "Tipo Prueba"}, "value": "Funcional "},
            
            {"field": {"name": "Resultado Obtenido"}, "value": resultado["obtenido"]}
        ]
    }

    try:
        response = requests.post(API_URL, json=payload, headers=headers)
        if response.status_code == 201:
            issue_id = response.json().get("issue", {}).get("id")
            captura = resultado.get("captura")
            if issue_id and captura and os.path.exists(captura):
                upload_url = f"{API_URL}/{issue_id}/files"
                with open(captura, 'rb') as f:
                    file_data = {'name': os.path.basename(captura), 'content': f.read()}
                    requests.post(upload_url, headers={"Authorization": TOKEN}, files={'file': (file_data['name'], file_data['content'])})
            print(f"-> Incidencia {resultado['caso']} reportada correctamente en Mantis.")
        else:
            print(f"Error al conectar con Mantis: {response.text}")
    except Exception as e:
        print(f"Error de red en integración Mantis: {e}")