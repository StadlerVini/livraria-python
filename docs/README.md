# Sistema de Gerenciamento de Livraria

Sistema completo para gerenciamento de livraria com banco de dados SQLite.

## 📋 Funcionalidades

- ✅ Adicionar, listar, atualizar e remover livros
- ✅ Buscar livros por autor
- ✅ Exportar/Importar dados em CSV
- ✅ Backup automático antes de modificações
- ✅ Sistema de validação de dados
- ✅ Arquitetura MVC organizada

## 🚀 Como Executar

### Requisitos
- Python 3.6 ou superior
- Bibliotecas padrão do Python (já incluídas)

### Instalação
```bash
# Clone ou baixe o projeto
cd sistema_livraria_organizado

# Execute o sistema
python main.py
```

## 📁 Estrutura do Projeto

```
sistema_livraria_organizado/
├── src/
│   ├── config/          # Configurações
│   ├── models/          # Banco de dados
│   ├── services/        # Lógica de negócio
│   ├── views/           # Interface do usuário
│   ├── controllers/     # Controladores
│   └── utils/           # Utilitários
├── data/                # Dados e backups
├── docs/                # Documentação
└── main.py              # Ponto de entrada
```

## 🏗️ Arquitetura

O projeto segue o padrão **MVC (Model-View-Controller)** com camada de serviços:

- **Models**: Acesso ao banco de dados
- **Views**: Interface com o usuário
- **Controllers**: Lógica de controle e fluxo
- **Services**: Regras de negócio
- **Utils**: Funções auxiliares

## 📝 Uso

1. Execute `python main.py`
2. Escolha uma opção do menu
3. Siga as instruções na tela

## 🔒 Backup

O sistema cria backups automáticos antes de:
- Adicionar livros
- Atualizar preços
- Remover livros
- Importar dados

Backups são salvos em: `data/backups/`

## 📊 Exportação/Importação

### Exportar
- Selecione opção 6 no menu
- Arquivo será salvo em: `data/exports/`

### Importar
- Prepare arquivo CSV com colunas: Título, Autor, Ano, Preço
- Selecione opção 7 no menu
- Informe o caminho do arquivo

## 🛠️ Tecnologias

- Python 3
- SQLite3
- CSV
- Pathlib

## 👨‍💻 Desenvolvimento

Este projeto foi desenvolvido como exemplo de sistema modular e organizado.

## 📄 Licença

Livre para uso educacional.
