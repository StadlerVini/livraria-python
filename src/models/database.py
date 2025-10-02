"""
Gerenciamento do banco de dados SQLite
"""
import sqlite3
from typing import List, Optional, Tuple
from ..config import Config


class Database:
    """Classe para gerenciamento do banco de dados"""
    
    def __init__(self):
        self.db_path = Config.DB_PATH
        self._criar_tabelas()
    
    def _criar_tabelas(self):
        """Cria as tabelas necessárias no banco de dados"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS livros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                ano_publicacao INTEGER NOT NULL,
                preco REAL NOT NULL
            )
        """)
        
        conn.commit()
        conn.close()
    
    def inserir_livro(self, titulo: str, autor: str, ano: int, preco: float) -> bool:
        """Insere um novo livro no banco de dados"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO livros (titulo, autor, ano_publicacao, preco)
                VALUES (?, ?, ?, ?)
            """, (titulo, autor, ano, preco))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir livro: {e}")
            return False
    
    def listar_todos_livros(self) -> List[Tuple]:
        """Retorna todos os livros cadastrados"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM livros ORDER BY id")
        livros = cursor.fetchall()
        
        conn.close()
        return livros
    
    def buscar_livro_por_id(self, livro_id: int) -> Optional[Tuple]:
        """Busca um livro específico pelo ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM livros WHERE id = ?", (livro_id,))
        livro = cursor.fetchone()
        
        conn.close()
        return livro
    
    def atualizar_preco_livro(self, livro_id: int, novo_preco: float) -> bool:
        """Atualiza o preço de um livro"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("UPDATE livros SET preco = ? WHERE id = ?", 
                          (novo_preco, livro_id))
            
            linhas_afetadas = cursor.rowcount
            conn.commit()
            conn.close()
            
            return linhas_afetadas > 0
        except Exception as e:
            print(f"Erro ao atualizar preço: {e}")
            return False
    
    def remover_livro(self, livro_id: int) -> bool:
        """Remove um livro do banco de dados"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
            
            linhas_afetadas = cursor.rowcount
            conn.commit()
            conn.close()
            
            return linhas_afetadas > 0
        except Exception as e:
            print(f"Erro ao remover livro: {e}")
            return False
    
    def buscar_livros_por_autor(self, autor: str) -> List[Tuple]:
        """Busca livros por nome do autor"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM livros 
            WHERE autor LIKE ? 
            ORDER BY titulo
        """, (f"%{autor}%",))
        
        livros = cursor.fetchall()
        conn.close()
        
        return livros
