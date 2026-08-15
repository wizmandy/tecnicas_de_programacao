from cadastro import normalizar_cpf

try:
    cpf = 123456789
    print(normalizar_cpf(cpf))

except(TypeError) as e:
    print("Erro de processamento:", e)