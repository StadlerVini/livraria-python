"""
Controlador principal do sistema (Controller)
"""
from ..services import LivroService
from ..views import View
from ..config import Config


class Controller:
    """Classe controladora principal"""
    
    def __init__(self):
        self.service = LivroService()
        self.view = View()
    
    def iniciar(self):
        """Inicia o sistema"""
        Config.criar_estrutura()
        print("✓ Sistema inicializado")
        
        self.view.exibir_cabecalho()
        self.executar_menu()
    
    def executar_menu(self):
        """Executa o loop do menu principal"""
        while True:
            self.view.exibir_menu()
            opcao = self.view.solicitar_entrada("\nEscolha uma opção: ")
            
            if opcao == "1":
                self._adicionar_livro()
            elif opcao == "2":
                self._exibir_livros()
            elif opcao == "3":
                self._atualizar_preco()
            elif opcao == "4":
                self._remover_livro()
            elif opcao == "5":
                self._buscar_por_autor()
            elif opcao == "6":
                self._exportar_csv()
            elif opcao == "7":
                self._importar_csv()
            elif opcao == "8":
                self._fazer_backup()
            elif opcao == "9":
                self._sair()
                break
            else:
                self.view.exibir_mensagem_erro("Opção inválida!")
    
    def _adicionar_livro(self):
        """Adiciona um novo livro"""
        print("\n--- ADICIONAR NOVO LIVRO ---")
        titulo = self.view.solicitar_entrada("Título: ")
        autor = self.view.solicitar_entrada("Autor: ")
        ano_str = self.view.solicitar_entrada("Ano de publicação: ")
        preco_str = self.view.solicitar_entrada("Preço: ")
        
        try:
            ano = int(ano_str)
            preco = float(preco_str)
            
            sucesso, mensagem = self.service.adicionar_livro(titulo, autor, ano, preco)
            
            if sucesso:
                self.view.exibir_mensagem_sucesso(mensagem)
            else:
                self.view.exibir_mensagem_erro(mensagem)
        except ValueError:
            self.view.exibir_mensagem_erro("Ano e preço devem ser números válidos!")
    
    def _exibir_livros(self):
        """Exibe todos os livros"""
        livros = self.service.listar_livros()
        self.view.exibir_livros(livros)
    
    def _atualizar_preco(self):
        """Atualiza o preço de um livro"""
        print("\n--- ATUALIZAR PREÇO ---")
        id_str = self.view.solicitar_entrada("ID do livro: ")
        preco_str = self.view.solicitar_entrada("Novo preço: ")
        
        try:
            livro_id = int(id_str)
            novo_preco = float(preco_str)
            
            sucesso, mensagem = self.service.atualizar_preco(livro_id, novo_preco)
            
            if sucesso:
                self.view.exibir_mensagem_sucesso(mensagem)
            else:
                self.view.exibir_mensagem_erro(mensagem)
        except ValueError:
            self.view.exibir_mensagem_erro("ID e preço devem ser números válidos!")
    
    def _remover_livro(self):
        """Remove um livro"""
        print("\n--- REMOVER LIVRO ---")
        id_str = self.view.solicitar_entrada("ID do livro: ")
        
        try:
            livro_id = int(id_str)
            confirmacao = self.view.solicitar_entrada(
                f"Tem certeza que deseja remover o livro ID {livro_id}? (s/n): "
            ).lower()
            
            if confirmacao == "s":
                sucesso, mensagem = self.service.remover_livro(livro_id)
                
                if sucesso:
                    self.view.exibir_mensagem_sucesso(mensagem)
                else:
                    self.view.exibir_mensagem_erro(mensagem)
            else:
                print("Operação cancelada.")
        except ValueError:
            self.view.exibir_mensagem_erro("ID deve ser um número válido!")
    
    def _buscar_por_autor(self):
        """Busca livros por autor"""
        print("\n--- BUSCAR POR AUTOR ---")
        autor = self.view.solicitar_entrada("Nome do autor: ")
        
        livros = self.service.buscar_por_autor(autor)
        
        if livros:
            print("\n" + "="*80)
            print(f"📚 LIVROS DO AUTOR: {autor}")
            print("="*80)
            self.view.exibir_livros(livros)
        else:
            self.view.exibir_mensagem_erro(f"Nenhum livro encontrado para '{autor}'")
    
    def _exportar_csv(self):
        """Exporta dados para CSV"""
        print("\n--- EXPORTAR DADOS ---")
        sucesso, mensagem = self.service.exportar_csv()
        
        if sucesso:
            self.view.exibir_mensagem_sucesso(mensagem)
        else:
            self.view.exibir_mensagem_erro(mensagem)
    
    def _importar_csv(self):
        """Importa dados de CSV"""
        print("\n--- IMPORTAR DADOS ---")
        arquivo = self.view.solicitar_entrada("Caminho do arquivo CSV: ")
        
        sucesso, mensagem = self.service.importar_csv(arquivo)
        
        if sucesso:
            self.view.exibir_mensagem_sucesso(mensagem)
        else:
            self.view.exibir_mensagem_erro(mensagem)
    
    def _fazer_backup(self):
        """Cria backup manual"""
        print("\n--- BACKUP MANUAL ---")
        sucesso, mensagem = self.service.fazer_backup_manual()
        
        if sucesso:
            self.view.exibir_mensagem_sucesso(mensagem)
        else:
            self.view.exibir_mensagem_erro(mensagem)
    
    def _sair(self):
        """Finaliza o sistema"""
        print("\n✓ Obrigado por usar o Sistema de Gerenciamento de Livraria!")
        print("="*80)
