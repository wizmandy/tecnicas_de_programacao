def processar_pedido(dados):
    if not dados["cpf"]: return False
    total = 0
    for i in dados["itens"]:
        total += i["preco"] * i["qtd"]
    imposto = total * 0.18
    db.execute("INSERT ...")
    smtp.send(dados["email"])
    print("ok")
    return total + imposto

def validar_cpf(cpf: atr) -> bool: ...
def calcular_total(itens) -> float: ...
def calcular_imposto(total) -> float: ...
def salvar_pedido(pedido) -> int: ...

def processar_pedido(dados):
    if not validar_cpf(dados.cpf):
        raise CpfInvalido
    total = calcular_total(dados.itens)
    total += calcular_imposto(total)
    return salvar_pedido(dados)