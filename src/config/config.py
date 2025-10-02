"""
Configurações do sistema
"""
from pathlib import Path


class Config:
    """Classe de configurações centralizadas"""
    
    # Diretórios base
    BASE_DIR = Path(__file__).parent.parent.parent
    DATA_DIR = BASE_DIR / "data" / "database"
    BACKUP_DIR = BASE_DIR / "data" / "backups"
    EXPORT_DIR = BASE_DIR / "data" / "exports"
    
    # Banco de dados
    DB_PATH = DATA_DIR / "livraria.db"
    
    # Configurações de backup
    MAX_BACKUPS = 5
    
    # Configurações gerais
    ENCODING = "utf-8"
    DATE_FORMAT = "%Y-%m-%d_%H-%M-%S"
    
    @classmethod
    def criar_estrutura(cls):
        """Cria a estrutura de diretórios de dados"""
        cls.DATA_DIR.mkdir(parents=True, exist_ok=True)
        cls.BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        cls.EXPORT_DIR.mkdir(parents=True, exist_ok=True)
