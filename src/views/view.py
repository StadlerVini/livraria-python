"""
Interface de visualização (View)
"""
from typing import List


class View:
    """Classe para interface com o usuário"""
    
    @staticmethod
    def exibir_menu():
        """Exibe o menu principal"""
        print("\n" + "-"*80)
        print("MENU PRINCIPAL")
        print("-"*80)
        print("1. Adicionar novo livro")
        print("2. Exibir todos os livros")
        print("3. Atualizar preço de um livro")
        print("4. Remover um livro")
        print("5. Buscar livros por autor")
        print("6. Exportar dados para CSV")
        print("7. Importar dados de CSV")
        print("8. Fazer backup do banco de dados")
        print("9. Sair")
        print("-"*80)
    
    @staticmethod
    def exibir_cabecalho():
        """Exibe o cabeçalho do sistema"""
        print("\n" + "="*80)
        print("🏪 SISTEMA DE GERENCIAMENTO DE LIVRARIA")
        print("="*80)
    
    @staticmethod
    def exibir_livros(livros: List):
        """Exibe lista de livros"""
        if not livros:
            print("\n📚 Nenhum livro cadastrado ainda.")
            return
        
        print("\n" + "="*80)
        print("📚 LIVROS CADASTRADOS")
        print("="*80)
        
        for livro in livros:
            print(f"\nID: {livro[0]}")
            print(f"Título: {livro[1]}")
            print(f"Autor: {livro[2]}")
            print(f"Ano: {livro[3]}")
            print(f"Preço: R$ {livro[4]:.2f}")
            print("-" * 80)
    
    @staticmethod
    def exibir_mensagem_sucesso(mensagem: str):
        """Exibe mensagem de sucesso"""
        print(f"\n✓ {mensagem}")
    
    @staticmethod
    def exibir_mensagem_erro(mensagem: str):
        """Exibe mensagem de erro"""
        print(f"\n❌ {mensagem}")
    
    @staticmethod
    def solicitar_entrada(prompt: str) -> str:
        """Solicita entrada do usuário"""
        return input(prompt).strip()
