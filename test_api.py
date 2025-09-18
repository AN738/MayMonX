# test_api_manual.py
# Esta es una prueba manual para verificar que la API de conversión esté respondiendo correctamente.
# Se recomienda ejecutarlo al hacer cambios importantes en la API.

import requests

# Tu clave aquí (pégala de nuevo desde el Dashboard)
API_KEY = "xasWPy72EkzdjkZPs828c2aZUloVGOBx" #Clave de la API

url = "https://api.apilayer.com/exchangerates_data/symbols"

headers = {
    "apikey": API_KEY
}

def probar_api():
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        data = response.json()
        if data.get("success", False):
            print("¡API funcionando correctamente!")
            print("Monedas disponibles:", data.get("symbols"))
        else:
            print("Error en la respuesta de la API:")
            print(data.get("error"))

    except requests.exceptions.HTTPError as errh:
        print(f"HTTP Error: {errh}")
    except requests.exceptions.RequestException as e:
        print(f"Request Exception: {e}")

if __name__ == "__main__":
    probar_api()

# Para testear la API, puedes ejecutar este script directamente.
# Terminal: python test_api.py