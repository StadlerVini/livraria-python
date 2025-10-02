"""
Serviços de negócio para gerenciamento de livros
"""
from typing import List, Tuple
from ..models import Database
from ..utils import FileManager, CSVHandler, Validator


class LivroService:
    """Classe de serviços para gerenciamento de livros"""
    
    def __init__(self):
        self.db = Database()
        self.file_manager = FileManager()
        self.csv_handler = CSVHandler()
        self.validator = Validator()
    
    def adicionar_livro(self, titulo: str, autor: str, ano: int, preco: float) -> Tuple[bool, str]:
        """Adiciona um novo livro"""
        if not self.validator.validar_texto(titulo):
            return False, "Título não pode estar vazio!"
        
        if not self.validator.validar_texto(autor):
            return False, "Autor não pode estar vazio!"
        
        if not self.validator.validar_ano(ano):
            return False, "Ano de publicação inválido!"
        
        if not self.validator.validar_preco(preco):
            return False, "Preço não pode ser negativo!"
        
        backup_nome = self.file_manager.criar_backup()
        sucesso = self.db.inserir_livro(titulo, autor, ano, preco)
        
        if sucesso:
            return True, f"Livro '{titulo}' adicionado! Backup: {backup_nome}"
        return False, "Erro ao adicionar livro!"
    
    def listar_livros(self) -> List:
        """Lista todos os livros"""
        return self.db.listar_todos_livros()
    
    def atualizar_preco(self, livro_id: int, novo_preco: float) -> Tuple[bool, str]:
        """Atualiza o preço de um livro"""
        if not self.validator.validar_preco(novo_preco):
            return False, "Preço não pode ser negativo!"
        
        livro = self.db.buscar_livro_por_id(livro_id)
        if not livro:
            return False, f"Livro com ID {livro_id} não encontrado!"
        
        backup_nome = self.file_manager.criar_backup()
        sucesso = self.db.atualizar_preco_livro(livro_id, novo_preco)
        
        if sucesso:
            return True, f"Preço atualizado! Backup: {backup_nome}"
        return False, "Erro ao atualizar preço!"
    
    def remover_livro(self, livro_id: int) -> Tuple[bool, str]:
        """Remove um livro"""
        livro = self.db.buscar_livro_por_id(livro_id)
        if not livro:
            return False, f"Livro com ID {livro_id} não encontrado!"
        
        backup_nome = self.file_manager.criar_backup()
        sucesso = self.db.remover_livro(livro_id)
        
        if sucesso:
            return True, f"Livro '{livro[1]}' removido! Backup: {backup_nome}"
        return False, "Erro ao remover livro!"
    
    def buscar_por_autor(self, autor: str) -> List:
        """Busca livros por autor"""
        return self.db.buscar_livros_por_autor(autor)
    
    def exportar_csv(self) -> Tuple[bool, str]:
        """Exporta livros para CSV"""
        livros = self.db.listar_todos_livros()
        
        if not livros:
            return False, "Nenhum livro para exportar!"
        
        try:
            arquivo_nome = self.csv_handler.exportar_para_csv(livros)
            return True, f"Exportado: {arquivo_nome} ({len(livros)} livros)"
        except Exception as e:
            return False, f"Erro ao exportar: {e}"
    
    def importar_csv(self, arquivo: str) -> Tuple[bool, str]:
        """Importa livros de CSV"""
        try:
            livros = self.csv_handler.importar_de_csv(arquivo)
            
            if not livros:
                return False, "Nenhum livro encontrado no arquivo!"
            
            backup_nome = self.file_manager.criar_backup()
            
            contador = 0
            for titulo, autor, ano, preco in livros:
                if self.db.inserir_livro(titulo, autor, ano, preco):
                    contador += 1
            
            return True, f"{contador} livro(s) importado(s)! Backup: {backup_nome}"
        except FileNotFoundError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Erro ao importar: {e}"
    
    def fazer_backup_manual(self) -> Tuple[bool, str]:
        """Cria um backup manual"""
        backup_nome = self.file_manager.criar_backup()
        if backup_nome:
            return True, f"Backup criado: {backup_nome}"
        return False, "Erro ao criar backup!"
