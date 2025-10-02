"""
Gerenciamento de arquivos e diretórios
"""
import os
import shutil
from pathlib import Path
from datetime import datetime
from ..config import Config


class FileManager:
    """Classe para gerenciamento de arquivos"""
    
    @staticmethod
    def criar_backup() -> str:
        """Cria um backup do banco de dados"""
        timestamp = datetime.now().strftime(Config.DATE_FORMAT)
        backup_path = Config.BACKUP_DIR / f"backup_livraria_{timestamp}.db"
        
        if Config.DB_PATH.exists():
            shutil.copy2(Config.DB_PATH, backup_path)
            FileManager._limpar_backups_antigos()
            return backup_path.name
        return ""
    
    @staticmethod
    def _limpar_backups_antigos():
        """Mantém apenas os backups mais recentes"""
        backups = sorted(
            Config.BACKUP_DIR.glob("backup_livraria_*.db"), 
            key=os.path.getmtime, 
            reverse=True
        )
        
        for backup in backups[Config.MAX_BACKUPS:]:
            backup.unlink()
