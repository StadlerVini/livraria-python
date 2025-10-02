"""
Manipulação de arquivos CSV
"""
import csv
from pathlib import Path
from datetime import datetime
from typing import List, Tuple
from ..config import Config


class CSVHandler:
    """Classe para manipulação de arquivos CSV"""
    
    @staticmethod
    def exportar_para_csv(livros: List[Tuple]) -> str:
        """Exporta livros para um arquivo CSV"""
        timestamp = datetime.now().strftime(Config.DATE_FORMAT)
        csv_path = Config.EXPORT_DIR / f"livros_exportados_{timestamp}.csv"
        
        with open(csv_path, "w", newline="", encoding=Config.ENCODING) as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["ID", "Título", "Autor", "Ano de Publicação", "Preço"])
            escritor.writerows(livros)
        
        return csv_path.name
    
    @staticmethod
    def importar_de_csv(arquivo_csv: str) -> List[Tuple]:
        """Importa livros de um arquivo CSV"""
        csv_path = Path(arquivo_csv)
        livros = []
        
        if not csv_path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_csv}")
        
        with open(csv_path, "r", encoding=Config.ENCODING) as arquivo:
            leitor = csv.reader(arquivo)
            next(leitor)  # Pula o cabeçalho
            
            for linha in leitor:
                if len(linha) >= 4:
                    titulo = linha[1] if len(linha) > 4 else linha[0]
                    autor = linha[2] if len(linha) > 4 else linha[1]
                    ano = int(linha[3] if len(linha) > 4 else linha[2])
                    preco = float(linha[4] if len(linha) > 4 else linha[3])
                    
                    livros.append((titulo, autor, ano, preco))
        
        return livros
