def somar_itens(*valores):
    print(f"Recebi estes valores: {valores}")
    return sum(valores)
valores = (10, 20, 30)
print(somar_itens(*valores)) # 3 valores
print(somar_itens(10, 20)) # 2 valores
print(somar_itens(1, 1, 1, 1, 1)) # 5 valores