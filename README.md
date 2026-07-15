# Laboratorio gRPC - Conversión de Monedas

Este repositorio contiene la implementación de un laboratorio de gRPC para realizar operaciones con monedas y cálculos matemáticos simples.

## 1. Actividades Completadas
- Ejecución del servidor y el cliente para los RPCs implementados originalmente (Convert, GetSupportedCurrencies, StreamRates).
- Modificación del archivo `proto/currency.proto` para agregar un nuevo método `Add` (suma de dos números) y `GetRate` (desafío para obtener la tasa de cambio sin convertir).
- Recompilación de los stubs de gRPC utilizando `grpc_tools.protoc`.
- Implementación de la lógica para los nuevos métodos en `server.py`.
- Llamadas y validaciones de los nuevos métodos desde `client.py`.

## 2. Evidencia de la Ejecución

A continuación se muestra el log de ejecución del `client.py` interactuando con el `server.py`:

```
Monedas soportadas:
 - USD: United States Dollar
 - EUR: Euro
 - GBP: British Pound

Convert 100.0 USD -> 92.0000 EUR (rate=0.92)

Stream de tasas (ejemplo, 5 items):
 1) USD -> EUR : rate=0.92
 2) USD -> GBP : rate=0.78
 3) EUR -> USD : rate=1.087
 4) EUR -> GBP : rate=0.85
 5) GBP -> USD : rate=1.28

Obtener Tasa (GetRate): USD -> GBP
Tasa de cambio: 0.78

Suma (Add): 5.5 + 4.5
Resultado de la suma: 10.0
```

## 3. Preguntas de Control

**¿Qué diferencia hay entre una RPC unary y server-streaming?**
- **Unary RPC:** Es el modelo más simple, donde el cliente envía una única petición al servidor y el servidor devuelve una única respuesta. Por ejemplo, el método `Convert` o el método `Add` donde se pide el cálculo y el servidor responde con un único resultado.
- **Server-Streaming RPC:** El cliente envía una única petición al servidor, y el servidor devuelve un flujo (stream) de múltiples respuestas a lo largo del tiempo. El cliente lee los mensajes del flujo hasta que no hay más datos. Por ejemplo, el método `StreamRates` o `GetSupportedCurrencies` que envían varios elementos continuamente o en una lista como flujo.

**¿Cómo manejarías el caso de una tasa no encontrada en el servidor?**
- La forma recomendada en gRPC es utilizar los códigos de estado y mensajes de error provistos por el propio framework. Si la tasa no se encuentra, se debe configurar el contexto del servidor (`context`) con un código de estado de error (por ejemplo, `NOT_FOUND` o `INVALID_ARGUMENT`) y un detalle descriptivo antes de retornar la respuesta.
- **Ejemplo en Python:**
```python
context.set_code(grpc.StatusCode.NOT_FOUND)
context.set_details(f"Rate not found for {from_currency} -> {to_currency}")
return currency_pb2.GetRateReply()
```
