import grpc
import currency_pb2
import currency_pb2_grpc
import time

def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = currency_pb2_grpc.CurrencyConverterStub(channel)

    # 1) Obtener monedas soportadas (server-stream)
    print("Monedas soportadas:")
    try:
        for currency in stub.GetSupportedCurrencies(currency_pb2.Empty()):
            print(f" - {currency.code}: {currency.name}")
    except grpc.RpcError as e:
        print("Error GetSupportedCurrencies:", e)

    # 2) Ejemplo de Convert (unary)
    req = currency_pb2.ConvertRequest(from_currency="USD", to_currency="EUR", amount=100.0)
    try:
        reply = stub.Convert(req)
        print(f"\nConvert {req.amount} {req.from_currency} -> {reply.converted_amount:.4f} {req.to_currency} (rate={reply.rate})")
    except grpc.RpcError as e:
        print("Convert error:", e)

    # 3) Escuchar StreamRates por 5 elementos (server stream)
    print("\nStream de tasas (ejemplo, 5 items):")
    try:
        stream = stub.StreamRates(currency_pb2.Empty())
        for i, item in enumerate(stream):
            print(f" {i+1}) {item.from_currency} -> {item.to_currency} : rate={item.rate}")
            if i >= 4:
                break
    except grpc.RpcError as e:
        print("StreamRates error:", e)

    # 4) Ejemplo de GetRate
    print("\nObtener Tasa (GetRate): USD -> GBP")
    req_rate = currency_pb2.GetRateRequest(from_currency="USD", to_currency="GBP")
    try:
        reply_rate = stub.GetRate(req_rate)
        print(f"Tasa de cambio: {reply_rate.rate}")
    except grpc.RpcError as e:
        print("GetRate error:", e)

    # 5) Ejemplo de Add
    print("\nSuma (Add): 5.5 + 4.5")
    req_add = currency_pb2.AddRequest(a=5.5, b=4.5)
    try:
        reply_add = stub.Add(req_add)
        print(f"Resultado de la suma: {reply_add.sum}")
    except grpc.RpcError as e:
        print("Add error:", e)

if __name__ == "__main__":
    run()
