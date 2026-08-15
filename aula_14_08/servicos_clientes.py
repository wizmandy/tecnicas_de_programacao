def validar_cliente(cpf: str) -> None:
    if not validar_cpf(cpf):
        raise CpfInvalidoError