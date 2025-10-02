"""
Sistema de Gerenciamento de Livraria
Ponto de entrada da aplicação
"""
from src.controllers import Controller


def main():
    """Função principal"""
    controller = Controller()
    controller.iniciar()


if __name__ == "__main__":
    main()
