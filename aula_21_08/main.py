from Projeto_Pedidos.pedidos import cadastrar_cliente
from Projeto_Pedidos.pedidos import cadastrar_produtos
from Projeto_Pedidos.pedidos import calcular_total
from Projeto_Pedidos.pedidos import emitir_recibo
from Projeto_Pedidos.somar_itens import somar_itens

cliente = cadastrar_cliente()

produtos = cadastrar_produtos()

valores = [p["valor"] for p in produtos]

subtotal, total = calcular_total(valores)

emitir_recibo(cliente, produtos, subtotal, total)

valores = (10, 20, 30)

resultado = somar_itens(*valores)

print(resultado)