# OpenAI-APIKeyTester
Automatic OpenAI API key validator with rate-limit handling and reporting
# Validador de API Keys de OpenAI

Script en Python para validar múltiples API keys de OpenAI de forma automática.

## 📋 Descripción

Este script valida API keys de OpenAI haciendo peticiones al endpoint `/v1/models` de la API. Para cada key verifica:
- Si la key es válida
- Cuántos modelos tiene disponibles
- Manejo de errores (timeouts, rate limits, etc.)

## 🚀 Instalación

### Requisitos

- Python 3.6 o superior
- Librería `requests`

### Instalar dependencias

```bash
pip install requests
```

o si usas pip3:

```bash
pip3 install requests
```

## 💻 Uso

### Opción 1: Usar las keys incluidas en el script

Simplemente ejecuta el script:

```bash
python validar_keys_openai.py
```

o

```bash
python3 validar_keys_openai.py
```

### Opción 2: Usar un archivo con tus keys

1. Crea un archivo de texto con tus API keys (una por línea):

```
sk-tu-primera-key-aqui
sk-tu-segunda-key-aqui
sk-tu-tercera-key-aqui
```

2. Ejecuta el script pasando el archivo como argumento:

```bash
python validar_keys_openai.py mis_keys.txt
```

### Ejemplo con el archivo incluido

```bash
python validar_keys_openai.py keys_ejemplo.txt
```

## 📊 Salida del Script

El script muestra:

1. **Progreso en tiempo real**: Muestra cada key siendo validada con su resultado
2. **Resumen final**: Estadísticas de keys válidas e inválidas
3. **Archivo de resultados**: Genera `resultados_validacion.txt` con todos los detalles

### Ejemplo de salida:

```
OpenAI API Key Validator
Fecha: 2024-12-18 10:30:00

Validando 50 API keys...
================================================================================

[1/50] Validando: sk-abcdef...ef12
✗ Key inválida o expirada

[2/50] Validando: sk-123456...5678
✗ Key inválida o expirada

...

================================================================================

RESUMEN DE VALIDACIÓN

Total de keys procesadas: 50
Keys válidas: 2
Keys inválidas: 48

Keys válidas:
  • sk-abc123...xyz9 - 47 modelos
  • sk-def456...uvw8 - 45 modelos

================================================================================

Resultados guardados en: resultados_validacion.txt
```

## ⚙️ Características

- ✅ Validación automática de múltiples keys
- ✅ Manejo de rate limits (con delays entre peticiones)
- ✅ Manejo de errores de conexión y timeouts
- ✅ Salida con colores para fácil lectura
- ✅ Generación de archivo de resultados
- ✅ Mostrar número de modelos disponibles por key válida

## 🔧 Personalización

Puedes modificar estos parámetros en el script:

```python
# Delay entre peticiones (segundos) para evitar rate limits
delay = 0.5

# Timeout de peticiones (segundos)
timeout = 10
```

## ⚠️ Notas Importantes

1. **Rate Limits**: El script incluye un delay de 0.5 segundos entre peticiones para evitar rate limits de la API de OpenAI

2. **Keys de Ejemplo**: Las keys incluidas en el script son ejemplos y NO son válidas. Reemplázalas con tus propias keys.

3. **Seguridad**: Nunca compartas tus API keys reales públicamente. Este script es para uso personal/interno.

4. **Privacidad**: Las keys se muestran ofuscadas en la salida (primeros 10 y últimos 4 caracteres)

## 📝 Formato del Archivo de Keys

El archivo debe contener una key por línea:

```
sk-primera-key-completa-aqui
sk-segunda-key-completa-aqui
sk-tercera-key-completa-aqui
```

- Líneas en blanco son ignoradas
- Solo se procesan líneas que empiezan con `sk-`

## 🐛 Solución de Problemas

### Error: ModuleNotFoundError: No module named 'requests'

Instala la librería requests:
```bash
pip install requests
```

### Error: Permission denied

Dale permisos de ejecución al script:
```bash
chmod +x validar_keys_openai.py
```

### Rate Limit alcanzado

Si ves muchos errores de rate limit, aumenta el delay:
```python
delay = 1.0  # Aumentar a 1 segundo
```

## 📄 Licencia

Este script es de uso libre para propósitos educativos y de testing.

## 🤝 Contribuciones

¿Mejoras? ¡Son bienvenidas! Algunas ideas:
- Exportar a CSV/JSON
- Validación paralela (con cuidado del rate limit)
- Verificar más endpoints
- Mostrar información de límites/usage

---

**Creado con ❤️ para validar API keys de forma eficiente**
