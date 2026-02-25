# Coletor de Relógios - Control ID AFD Downloader

## 📋 Descrição

Este projeto é uma aplicação desktop desenvolvida em Python com interface gráfica (Tkinter) que permite automatizar o download dos arquivos AFD (Arquivo Fonte de Dados) de relógios de ponto Control ID através de sua API.

A aplicação oferece uma interface intuitiva para gerenciar múltiplos relógios, autenticar-se neles, baixar os arquivos AFD e salvá-los em uma pasta de destino configurável.

## ✨ Funcionalidades

- ✅ Interface gráfica amigável com Tkinter
- ✅ Carregamento automático de relógios a partir de arquivo de configuração
- ✅ Processamento em lote de múltiplos relógios
- ✅ Barra de progresso com percentual
- ✅ Status detalhado de cada etapa do processo:
  - Autenticação
  - Download do arquivo AFD
  - Salvamento do arquivo
- ✅ Validações de entrada
- ✅ Feedback visual com cores (sucesso, erro, processamento)
- ✅ Tratamento de erros com mensagens descritivas

## 🚀 Requisitos

- Python 3.6+
- Tkinter (geralmente incluído com Python)
- requests
- configparser

## 📦 Instalação

1. Clone ou baixe o projeto:
```bash
git clone <repositório>
cd controlid-adf-downloader
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure o arquivo `relogios.ini` com os dados dos seus relógios (veja seção abaixo)

## ⚙️ Configuração do arquivo `relogios.ini`

O arquivo `relogios.ini` deve ser criado na raiz do projeto e contém as informações dos relógios que você deseja processar.

### Formato do arquivo

```ini
[relogio_1]
numero=01
ip=192.168.1.100
usuario=admin
senha=senha123

[relogio_2]
numero=02
ip=192.168.1.101
usuario=admin
senha=senha123

[relogio_3]
numero=03
ip=192.168.1.102
usuario=admin
senha=senha123
```

### Explicação dos campos

| Campo | Descrição |
|-------|-----------|
| `numero` | Número identificador do relógio (ex: 01, 02, 03) |
| `ip` | Endereço IP do relógio na rede |
| `usuario` | Nome de usuário para autenticação |
| `senha` | Senha do usuário para autenticação |

### Exemplo completo

```ini
[relógio_matriz]
numero=01
ip=192.168.0.50
usuario=admin
senha=minhasenha

[relógio_filial_sp]
numero=02
ip=10.0.0.15
usuario=gerente
senha=outrasenha

[relógio_filial_rj]
numero=03
ip=10.0.0.16
usuario=gerente
senha=outrasenha
```

## 🎯 Como usar

1. **Inicie a aplicação:**
```bash
python main.py
```

2. **Interface da aplicação:**
   - A tabela superior exibe os relógios carregados do arquivo `relogios.ini`
   - Cada relógio mostra: Número, IP, Usuário e Senha

3. **Selecione a pasta destino:**
   - Clique em "Selecionar" na seção "Pasta destino"
   - Escolha o diretório onde os arquivos AFD serão salvos

4. **Execute o processamento:**
   - Clique no botão "Executar"
   - A aplicação iniciará o processamento de todos os relógios

5. **Acompanhe o progresso:**
   - **Barra de progresso:** Exibe visualmente o progresso geral (0% a 100%)
   - **Label de status:** Exibe informações em tempo real:
     - Qual relógio está sendo processado
     - Qual é a etapa atual (Autenticando, Baixando arquivo AFD, Salvando arquivo)
     - Mensagens de sucesso ou erro

## 📊 Fluxo de processamento

Para cada relógio configurado, a aplicação realiza as seguintes etapas:

```
1. Autenticação
   ↓
2. Download do arquivo AFD via API
   ↓
3. Processamento do arquivo
   ↓
4. Salvamento com nome formatado
```

### Nome do arquivo gerado

Os arquivos baixados são salvos com o seguinte formato:

```
AFD_XX_DDMMYYYY.txt
```

Onde:
- `XX` = Número do relógio (com 2 dígitos)
- `DDMMYYYY` = Data do download (dia, mês, ano)

**Exemplo:** `AFD_01_25022026.txt`

## ⚠️ Validações

A aplicação realiza as seguintes validações:

- ❌ Arquivo `relogios.ini` não encontrado → Exibe erro
- ❌ Nenhum relógio configurado no arquivo → Exibe erro
- ❌ Pasta destino não selecionada → Exibe erro
- ❌ Nenhum relógio para processar → Exibe erro
- ❌ Erro de autenticação ou download → Exibe mensagem de erro detalhada

## 🎨 Indicadores visuais

- **Cinza:** Status inicial/aguardando
- **Azul:** Operação iniciada
- **Laranja:** Processamento em andamento
- **Verde:** Operação concluída com sucesso
- **Vermelho:** Erro detectado

## 🔍 Troubleshooting

### "Arquivo relogios.ini não encontrado"
- Certifique-se de que o arquivo `relogios.ini` está na raiz do projeto
- Verifique o nome do arquivo (sensível a maiúsculas/minúsculas)

### "Nenhum relógio encontrado no arquivo"
- Verifique se o arquivo `relogios.ini` possui seções configuradas corretamente
- Cada relógio deve estar em uma seção `[nome_da_secao]`

### "Login failed"
- Verifique as credenciais (usuário e senha)
- Certifique-se de que o IP do relógio está correto
- Verifique se o relógio está acessível na rede

### "Download failed"
- Verifique a conexão de rede
- Certifique-se de que o relógio está ligado
- Verifique se a sessão de autenticação ainda é válida

## 📝 Estrutura do projeto

```
controlid-adf-downloader/
├── main.py                 # Arquivo principal com a interface gráfica
├── relogios.ini           # Arquivo de configuração dos relógios
├── requirements.txt       # Dependências do projeto
├── README.md             # Este arquivo
└── src/
    └── api.py            # Funções de integração com API dos relógios
```

## 🔐 Segurança

- As credenciais são armazenadas em arquivo local (`relogios.ini`)
- Recomenda-se proteger este arquivo adequadamente