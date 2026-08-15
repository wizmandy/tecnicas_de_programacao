import re

class Cliente:
    def __init__(self, cpf: str):
        self.cpf = cpf

def normalizar_cpf(cpf: str) -> str:
    """Função responsável por normalizar o CPF e retornar o CPF limpo de caracteres
        que não são digitos, utilizando regex.
    
        Args: cpf(str) = recebe um valor de cpf do tipo string para que seja processado.
        
        Saída: retorna o CPF normalizado, contendo apenas os dígitos, removendo pontos, traços e
        outros caracteres que não sejam números."""
    if not cpf == str:
        tipo = type(cpf)
        raise TypeError(f"Erro de tipo: O tipo informado de cpf, não corresponde com o esperado pela função. Tipo esperado = str, informado: {tipo}")
    return re.sub(r"\D", "", cpf)

def validar_cpf(cpf: str) -> bool:
    """Função responsável por validar se o CPF possui exatamente 11 dígitos
        e se todos os seus caracteres são numéricos.
    
        Args: cpf(str) = recebe um valor de CPF do tipo string para que seja validado.
    
        Saída: retorna True caso o CPF possua 11 dígitos e seja composto apenas por números,
        caso contrário, retorna False."""
    return len(cpf) == 11 and cpf.isdigit()

def salvar_cliente(cpf: str) -> Cliente:
    cliente = Cliente(cpf)

def cadastrar_cliente(cpf: str) -> Cliente:
    """Função responsável por normalizar e validar o CPF antes de cadastrar o cliente.

        Args: cpf(str) = recebe um valor de CPF do tipo string para que seja normalizado
        e validado.

        Saída: retorna um objeto Cliente com o CPF cadastrado caso o CPF seja válido.
        Caso o CPF seja inválido, retorna um erro informando que o CPF é inválido."""
    cpf = normalizar_cpf(cpf)
    if not validar_cpf(cpf):
        raise ValueError("CPF inválido")
    return salvar_cliente(cpf)