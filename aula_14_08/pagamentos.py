def processar_pagamento(pedido: Pedido) -> Recibo:
    try:
        recibo = gateway.cobrar(pedido)
    except CartaoRecusadoError:
        raise
    except TimeoutError as exc:
        logger.error("gateway fora: %s", exc)
        raise
    else:
        registrar_sucesso(recibo)
        return recibo
    finally:
        fechar_conexao()