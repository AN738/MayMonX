# Convertidor/views.py

from django.shortcuts import render
import requests
from datetime import datetime, timedelta

ACCESS_KEY = "zEG67iXDkkFXhhSQ2XOSlyo6UZ6yCfaw"  # Clave de API válida


# view
def convertidor_view(request): 
    """
    Vista principal que maneja tanto la carga inicial como la conversión de divisas.
    """
    print("Vista de conversion Activada!")  # Para depuración
    resultado = None
    origen = destino = monto = None
    historial_tasas = {}

    monedas = obtener_monedas_disponibles()  # Siempre las necesitamos, GET o POST
    print("Monedas disponibles:", monedas)  # Para depuración

    if request.method == 'POST':
        print("POST recibido:", request.POST)  # <-- Esto mostrará lo que el usuario envía en el formulario
        try:
            monto = float(request.POST.get('monto', 0))
            origen = request.POST.get('origen', '').upper()
            destino = request.POST.get('destino', '').upper()

            if not origen or not destino:
                raise ValueError("Source and destination currencies are required.")

            tasa = obtener_tasa(origen, destino)
            if tasa is not None:
                resultado = round(monto * tasa, 2)
                # esto obtiene historial solo si la conversion fue exitosa
                historial_tasas = obtener_historial_tasas(origen, destino)
            else:
                resultado = "Conversion rate could not be obtained."

        except ValueError as e:
            resultado = f"Error: {e}"
        if resultado is None:
            resultado = "There was an error retrieving the conversion rate. Please check the currencies."
        
    fechas = list(historial_tasas.keys())
    tasas = list(historial_tasas.values())

    print("Resultado a mostrar:", resultado) # Para depuración
    
    monedas_con_banderas = {
        codigo: f"{obtener_bandera(codigo)} {nombre}"
        for codigo, nombre in monedas.items()
    }

    
    return render(request, 'convertidor/convertidor.html', {
        'resultado': resultado,
        'origen': origen,
        'destino': destino,
        'monto': monto,
        'monedas': monedas_con_banderas,  # Mostrar monedas con banderas
        'historial' : historial_tasas, #lo pase al HTML para mostrarlo
        'fechas': fechas,  # Fechas para el gráfico
        'tasas': tasas,    # Tasas para el gráfico
    })




def obtener_tasa(origen, destino):
    """
    Obtiene la tasa de cambio entre dos monedas usando la API de apilayer.
    
        origen: Código de la moneda de origen (ej. 'USD').
        destino: Código de la moneda destino (ej. 'EUR').
    """
    url = f"https://api.apilayer.com/exchangerates_data/convert?from={origen}&to={destino}&amount=1"
    headers = {
        "apikey": ACCESS_KEY
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        print("Respuesta conversión:", data)  # Para depuración

        # Asegúrar 'result'
        if data.get("success", False) and "result" in data:
            return data["result"]
        else:
            print("Conversion error:", data.get("error", "Respuesta inesperada"))
            return None

    except (requests.RequestException, ValueError) as e:
        print(f"Error getting exchange rate: {e}")
        return None


# adviable
def obtener_monedas_disponibles():
    """
    Consulta a la API las monedas disponibles y devuelve un diccionario.
    Returns:
        dict: Diccionario con códigos de moneda y sus nombres.
    """
    url = "https://api.apilayer.com/exchangerates_data/symbols"
    headers = {
        "apikey": ACCESS_KEY
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        print("Respuesta completa de la API:", data)  # Para depuración

        return data.get("symbols", {})
    except requests.RequestException as e:
        print(f"Error getting available currencies: {e}")
        return {}
    




def obtener_historial_tasas(origen, destino):
    """
    Consulta la API de apilayer para obtener las tasas de cambio históricas
    entre 'origen' y 'destino' durante los últimos 7 días.

    Returns:
        dict: Un diccionario con fechas como claves y tasas como valores.
    """
    historial = {}
    headers = {
        "apikey": ACCESS_KEY
    }

    for i in range(6, -1, -1):  # Del día más antiguo al actual
        fecha = (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d')
        url = f"https://api.apilayer.com/exchangerates_data/{fecha}?base={origen}&symbols={destino}"

        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            data = response.json()

            if data.get("success") and destino in data.get("rates", {}):
                historial[fecha] = round(data["rates"][destino], 4)
            else:
                print(f"[!] No rate found for {fecha}") # date not found

        except requests.RequestException as e:
            print(f"[X] Error getting rate for {fecha}: {e}")

    return historial



def obtener_bandera(codigo_moneda):
    """
    Devuelve el emoji de bandera correspondiente al código de moneda si aplica.
    """
    # Mapea moneda a código de país ISO (algunos no coinciden)
    conversion_pais = {
        'EUR': 'EU', 'USD': 'US', 'GBP': 'GB', 'JPY': 'JP',
        'MXN': 'MX', 'CAD': 'CA', 'AUD': 'AU', 'BRL': 'BR',
        'CNY': 'CN', 'INR': 'IN', 'KRW': 'KR', 'RUB': 'RU',
        'CHF': 'CH', 'NZD': 'NZ', 'ZAR': 'ZA', 'TRY': 'TR',
        'SEK': 'SE', 'NOK': 'NO', 'DKK': 'DK', 'PLN': 'PL',
        'HKD': 'HK', 'SGD': 'SG', 'MYR': 'MY', 'THB': 'TH',
        'IDR': 'ID', 'PHP': 'PH', 'VND': 'VN', 'AED': 'AE',
        'ARS': 'AR', 'CLP': 'CL', 'COP': 'CO', 'PEN': 'PE',
                # Lista para Expandir con mas monedas
    }

    codigo_pais = conversion_pais.get(codigo_moneda, '')
    if not codigo_pais:
        return ''  # No bandera si no se conoce el país

    # Convertir letras a símbolos regionales
    return codigo_pais