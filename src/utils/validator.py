"""
Validação de dados de entrada
"""
from datetime import datetime


class Validator:
    """Classe para validação de dados"""
    
    @staticmethod
    def validar_ano(ano: int) -> bool:
        """Valida o ano de publicação"""
        return 0 <= ano <= datetime.now().year + 1
    
    @staticmethod
    def validar_preco(preco: float) -> bool:
        """Valida o preço"""
        return preco >= 0
    
    @staticmethod
    def validar_texto(texto: str) -> bool:
        """Valida se o texto não está vazio"""
        return texto.strip() != ""
