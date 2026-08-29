from Projeto_Pedidos.pedidos import cadastrar_cliente

cliente = {"nome": "Amanda", "telefone": "(43) 99824-0781", "endereco": "rua das flores, nº 249"}

from Projeto_Pedidos.pedidos import cadastrar_produtos

produtos = {"nome": "Teclado", "Valor": "500.00", "nome": "Mouse", "Valor": "300.00"}

from Projeto_Pedidos.pedidos import calcular_total

valores = 500.00, 300.00
total = calcular_total(valores)

from Projeto_Pedidos.pedidos import emitir_recibo

recibo = emitir_recibo(cliente, produtos, total)

from somar_itens import somar_itens

valores = 10, 20, 30
resultado = somar_itens(valores)