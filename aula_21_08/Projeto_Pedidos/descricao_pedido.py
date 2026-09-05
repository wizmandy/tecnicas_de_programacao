def descrever_pedido(cliente, **extras):
    print("Cliente: ", cliente)
    for chave, valor in extras.items():
        print(f" {chave} - {valor}")