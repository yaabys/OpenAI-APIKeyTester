import requests
import sys
import time
from typing import List, Dict
from datetime import datetime

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def validar_key(api_key: str, timeout: int = 10) -> Dict:
    """
    Valida una API key de OpenAI haciendo una petición al endpoint /v1/models
    
    Args:
        api_key: La API key a validar
        timeout: Tiempo máximo de espera para la petición
        
    Returns:
        Dict con información sobre la validación
    """
    url = "https://api.openai.com/v1/models"
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    
    resultado = {
        "key": api_key,
        "valida": False,
        "mensaje": "",
        "modelos_disponibles": 0,
        "status_code": None
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        resultado["status_code"] = response.status_code
        
        if response.status_code == 200:
            data = response.json()
            resultado["valida"] = True
            resultado["modelos_disponibles"] = len(data.get("data", []))
            resultado["mensaje"] = f"✓ Key válida - {resultado['modelos_disponibles']} modelos disponibles"
        elif response.status_code == 401:
            resultado["mensaje"] = "✗ Key inválida o expirada"
        elif response.status_code == 429:
            resultado["mensaje"] = "⚠ Rate limit alcanzado"
        else:
            resultado["mensaje"] = f"✗ Error HTTP {response.status_code}"
            
    except requests.exceptions.Timeout:
        resultado["mensaje"] = "⏱ Timeout - La petición tardó demasiado"
    except requests.exceptions.ConnectionError:
        resultado["mensaje"] = "🔌 Error de conexión"
    except Exception as e:
        resultado["mensaje"] = f"✗ Error: {str(e)}"
    
    return resultado

def procesar_keys(keys: List[str], delay: float = 0.5) -> List[Dict]:
    """
    Procesa una lista de API keys
    
    Args:
        keys: Lista de API keys
        delay: Delay entre peticiones en segundos (para evitar rate limits)
        
    Returns:
        Lista de resultados de validación
    """
    resultados = []
    total_keys = len(keys)
    
    print(f"\n{Colors.BOLD}{Colors.BLUE}Validando {total_keys} API keys...{Colors.RESET}\n")
    print("=" * 80)
    
    for idx, key in enumerate(keys, 1):
        # Mostrar progreso
        key_preview = f"{key[:10]}...{key[-4:]}" if len(key) > 14 else key
        print(f"\n[{idx}/{total_keys}] Validando: {key_preview}")
        
        resultado = validar_key(key)
        resultados.append(resultado)
        
        if resultado["valida"]:
            print(f"{Colors.GREEN}{resultado['mensaje']}{Colors.RESET}")
        elif "Rate limit" in resultado["mensaje"]:
            print(f"{Colors.YELLOW}{resultado['mensaje']}{Colors.RESET}")
        else:
            print(f"{Colors.RED}{resultado['mensaje']}{Colors.RESET}")
        
        if idx < total_keys:
            time.sleep(delay)
    
    return resultados

def mostrar_resumen(resultados: List[Dict]):
    """Muestra un resumen de los resultados"""
    print("\n" + "=" * 80)
    print(f"\n{Colors.BOLD}{Colors.BLUE}RESUMEN DE VALIDACIÓN{Colors.RESET}\n")
    
    validas = [r for r in resultados if r["valida"]]
    invalidas = [r for r in resultados if not r["valida"]]
    
    print(f"Total de keys procesadas: {len(resultados)}")
    print(f"{Colors.GREEN}Keys válidas: {len(validas)}{Colors.RESET}")
    print(f"{Colors.RED}Keys inválidas: {len(invalidas)}{Colors.RESET}")
    
    if validas:
        print(f"\n{Colors.GREEN}Keys válidas:{Colors.RESET}")
        for r in validas:
            key_preview = f"{r['key'][:10]}...{r['key'][-4:]}"
            print(f"  • {key_preview} - {r['modelos_disponibles']} modelos")
    
    print("\n" + "=" * 80)

def leer_keys_desde_archivo(archivo: str) -> List[str]:
    """Lee las keys desde un archivo de texto (una key por línea)"""
    try:
        with open(archivo, 'r') as f:
            keys = [line.strip() for line in f if line.strip() and line.strip().startswith('sk-')]
        return keys
    except FileNotFoundError:
        print(f"{Colors.RED}Error: No se encontró el archivo '{archivo}'{Colors.RESET}")
        sys.exit(1)
    except Exception as e:
        print(f"{Colors.RED}Error al leer el archivo: {str(e)}{Colors.RESET}")
        sys.exit(1)

def main():
    print(f"{Colors.BOLD}OpenAI API Key Validator{Colors.RESET}")
    print(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    if len(sys.argv) > 1:
        archivo = sys.argv[1]
        print(f"Leyendo keys desde: {archivo}")
        keys = leer_keys_desde_archivo(archivo)
    else:
        # Keys en literales
        keys = [
            "sk-abcdef1234567890abcdef1234567890abcdef12",
            "sk-1234567890abcdef1234567890abcdef12345678",
            "sk-abcdefabcdefabcdefabcdefabcdefabcdef12",
            "sk-7890abcdef7890abcdef7890abcdef7890abcd",
            "sk-1234abcd1234abcd1234abcd1234abcd1234abcd",
            "sk-abcd1234abcd1234abcd1234abcd1234abcd1234",
            "sk-5678efgh5678efgh5678efgh5678efgh5678efgh",
            "sk-efgh5678efgh5678efgh5678efgh5678efgh5678",
            "sk-ijkl1234ijkl1234ijkl1234ijkl1234ijkl1234",
            "sk-mnop5678mnop5678mnop5678mnop5678mnop5678",
            "sk-qrst1234qrst1234qrst1234qrst1234qrst1234",
            "sk-uvwx5678uvwx5678uvwx5678uvwx5678uvwx5678",
            "sk-1234ijkl1234ijkl1234ijkl1234ijkl1234ijkl",
            "sk-5678mnop5678mnop5678mnop5678mnop5678mnop",
            "sk-qrst5678qrst5678qrst5678qrst5678qrst5678",
            "sk-uvwx1234uvwx1234uvwx1234uvwx1234uvwx1234",
            "sk-1234abcd5678efgh1234abcd5678efgh1234abcd",
            "sk-5678ijkl1234mnop5678ijkl1234mnop5678ijkl",
            "sk-abcdqrstefghuvwxabcdqrstefghuvwxabcdqrst",
            "sk-ijklmnop1234qrstijklmnop1234qrstijklmnop",
            "sk-1234uvwx5678abcd1234uvwx5678abcd1234uvwx",
            "sk-efghijkl5678mnopabcd1234efghijkl5678mnop",
            "sk-mnopqrstuvwxabcdmnopqrstuvwxabcdmnopqrst",
            "sk-ijklmnopqrstuvwxijklmnopqrstuvwxijklmnop",
            "sk-abcd1234efgh5678abcd1234efgh5678abcd1234",
            "sk-1234ijklmnop5678ijklmnop1234ijklmnop5678",
            "sk-qrstefghuvwxabcdqrstefghuvwxabcdqrstefgh",
            "sk-uvwxijklmnop1234uvwxijklmnop1234uvwxijkl",
            "sk-abcd5678efgh1234abcd5678efgh1234abcd5678",
            "sk-ijklmnopqrstuvwxijklmnopqrstuvwxijklmnop",
            "sk-1234qrstuvwxabcd1234qrstuvwxabcd1234qrst",
            "sk-efghijklmnop5678efghijklmnop5678efghijkl",
            "sk-mnopabcd1234efghmnopabcd1234efghmnopabcd",
            "sk-ijklqrst5678uvwxijklqrst5678uvwxijklqrst",
            "sk-1234ijkl5678mnop1234ijkl5678mnop1234ijkl",
            "sk-abcdqrstefgh5678abcdqrstefgh5678abcdqrst",
            "sk-ijklmnopuvwx1234ijklmnopuvwx1234ijklmnop",
            "sk-efgh5678abcd1234efgh5678abcd1234efgh5678",
            "sk-mnopqrstijkl5678mnopqrstijkl5678mnopqrst",
            "sk-1234uvwxabcd5678uvwxabcd1234uvwxabcd5678",
            "sk-ijklmnop5678efghijklmnop5678efghijklmnop",
            "sk-abcd1234qrstuvwxabcd1234qrstuvwxabcd1234",
            "sk-1234efgh5678ijkl1234efgh5678ijkl1234efgh",
            "sk-5678mnopqrstuvwx5678mnopqrstuvwx5678mnop",
            "sk-abcdijkl1234uvwxabcdijkl1234uvwxabcdijkl",
            "sk-ijklmnopabcd5678ijklmnopabcd5678ijklmnop",
            "sk-1234efghqrstuvwx1234efghqrstuvwx1234efgh",
            "sk-5678ijklmnopabcd5678ijklmnopabcd5678ijkl",
            "sk-abcd1234efgh5678abcd1234efgh5678abcd1234",
            "sk-ijklmnopqrstuvwxijklmnopqrstuvwxijklmnop",
        ]
        print(f"{Colors.YELLOW}Usando keys del script (ejemplo).{Colors.RESET}")
        print(f"{Colors.YELLOW}Para usar un archivo: python {sys.argv[0]} archivo_keys.txt{Colors.RESET}")
    
    if not keys:
        print(f"{Colors.RED}No se encontraron keys para validar.{Colors.RESET}")
        sys.exit(1)
    
    resultados = procesar_keys(keys, delay=0.5)
    
    mostrar_resumen(resultados)
    
    try:
        with open('resultados_validacion.txt', 'w') as f:
            f.write(f"Validación de API Keys - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 80 + "\n\n")
            for r in resultados:
                estado = "VÁLIDA" if r["valida"] else "INVÁLIDA"
                f.write(f"{r['key']}: {estado} - {r['mensaje']}\n")
        print(f"\n{Colors.GREEN}Resultados guardados en: resultados_validacion.txt{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.YELLOW}No se pudieron guardar los resultados: {str(e)}{Colors.RESET}")

if __name__ == "__main__":
    main()