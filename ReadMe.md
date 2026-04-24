# 🤖 Assistente Virtual para Pesquisa de Preços

Este projeto implementa um assistente virtual inteligente utilizando **Streamlit** para a interface web e **Google Gemini (PydanticAI)** para processamento de perguntas e extração de informações de preços de motocicletas a partir de uma tabela em PDF.

## 📌 Funcionalidades

- Interface interativa de chat com o usuário.
- Upload implícito de um PDF (`Tabela Preço.pdf`) contendo dados de produtos (código, linha, aplicação, descrição e preço).
- Utilização de um agente de IA (Gemini 2.5 Flash) para interpretar perguntas e retornar dados estruturados.
- Exibição formatada das informações do produto encontrado.
- Tratamento de erros e fallback para pesquisas sem resultado.
- Armazenamento do histórico de mensagens na sessão do Streamlit.

---

## 🧠 Arquitetura do Código Fonte (`main.py`)

### 1. Importações

```python
import streamlit as st
import os
from dotenv import load_dotenv
from pydantic_ai import Agent, BinaryContent
from pydantic import BaseModel
from pathlib import Path

. streamlit: framework para criação da interface web.

. os / dotenv: gerenciamento de variáveis de ambiente (chave da API).

. pydantic_ai: agente de IA que integra com o Google Gemini.

. pydantic.BaseModel: define o schema de saída dos dados.

. pathlib.Path: manipulação segura do caminho do arquivo PDF.

3. Definição do Caminho do PDF
python
pdf_path = Path("Tabela Preço.pdf")


4. Leitura das Instruções do Sistema python

with open('instrucoes.txt', 'r', encoding='utf-8') as file:
    content = file.read()
Lê um arquivo de texto (instrucoes.txt) que contém as instruções de sistema para o agente de IA (ex.: comportamento, formato de resposta, regras de negócio).

5. Definição do Modelo de Saída (Pydantic) python
class MotoInfo(BaseModel):
    codigo : int
    linha : str
    aplicacao : str
    descricao : str
    preco : float

Garante que a resposta do agente seja estruturada e validada automaticamente.

6. Função ia_agent(pergunta)
python
def ia_agent(pergunta):
    try:
        agent = Agent("google-gla:gemini-2.5-flash",
                      instructions=content, 
                      output_type=MotoInfo)
        result = agent.run_sync([pergunta, BinaryContent(data = pdf_path.read_bytes(), media_type='application/pdf')])
        return result
    except Exception as e:
        print(f"Error occurred: {e}")

Cria um agente Gemini com as instruções do arquivo .txt.

Envia a pergunta do usuário e o conteúdo do PDF como BinaryContent.

O agente retorna um objeto do tipo MotoInfo com os dados extraídos.

Em caso de erro, retorna None.

7. Função app()
Responsável pela interface Streamlit:

Título e texto explicativo.

Sidebar com data atual e link de documentação.

Campo de chat (st.chat_input).

Histórico de mensagens armazenado em st.session_state["mensagens"].

Para cada nova mensagem do usuário:

Chama ia_agent().

Formata a resposta com emojis e quebras de linha.

Exibe a conversa atualizada.

8. Execução Principal python 

if __name__ == "__main__":
    app()
Inicia o aplicativo Streamlit.

📦 Tecnologias Utilizadas 

Biblioteca	Versão (sugerida)	Finalidade
Streamlit	≥ 1.28	Interface web interativa
Pydantic	≥ 2.0	Validação e estruturação dos dados
pydantic-ai	≥ 0.0.5	Agente de IA com integração ao Gemini
python-dotenv	≥ 1.0	Gerenciamento de variáveis de ambiente
google-generativeai	(instalado implicitamente)	Modelo Gemini 2.5 Flash


📁 Estrutura de Arquivos Esperada
text
projeto/
├── main.py                 # Código principal
├── instrucoes.txt          # Instruções de sistema para o agente
├── Tabela Preço.pdf        # PDF com os dados dos produtos
├── .env                    # GOOGLE_API_KEY=sua_chave_aqui
└── requirements.txt        # Lista de dependências


🚀 Como Executar
1. Clone o repositório e acesse a pasta
bash
git clone https://seu-repositorio
cd nome-do-projeto
2. Crie um ambiente virtual (opcional, mas recomendado)
bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

3. Instale as dependências
bash
pip install streamlit pydantic pydantic-ai python-dotenv google-generativeai
Ou crie um requirements.txt:

txt
streamlit>=1.28.0
pydantic>=2.0.0
pydantic-ai>=0.0.5
python-dotenv>=1.0.0
google-generativeai>=0.3.0
E instale com:

bash
pip install -r requirements.txt
4. Configure a chave de API
Crie um arquivo .env:

env
GOOGLE_API_KEY=AIzaSy...
5. Prepare os arquivos auxiliares
instrucoes.txt: deve conter instruções como:

text
Você é um assistente especializado em consultar preços de motocicletas e peças.
Sempre retorne os dados no formato: código, linha, aplicação, descrição e preço.
Se não encontrar a informação, responda de forma amigável.
Tabela Preço.pdf: coloque um PDF com as colunas (Código, Linha, Aplicação, Descrição, Preço).

6. Execute o app
bash
streamlit run main.py

🖼️ Exemplo de Uso

Usuário:

Qual o preço da peça da moto modelo X?

Assistente:

text
◳ CÓDIGO: 12345

 📦LINHA: Esportiva

 🏍️APLICAÇÃO: Modelo X 2024

 📋DESCRIÇÃO: Motocicleta 600cc, injeção eletrônica

 💰PREÇO: R$ 39.900,00


# Exemplo de saída:

![alt text](image.png)


⚠️ Tratamento de Erros
Se o agente não retornar dados válidos (response_assistente == None), o assistente exibe:

"Desculpe, não foi possível encontrar as informações solicitadas. Por favor, tente novamente ou verifique os dados fornecidos."

Exceções durante a chamada da API são capturadas e retornam None, evitando quebra da interface.

🔐 Segurança
A chave da API não fica exposta no código — usada via variável de ambiente.

O PDF é lido em bytes e enviado diretamente ao modelo, sem armazenamento intermediário inseguro.

📄 Licença
Este projeto pode ser utilizado para fins educacionais e comerciais, desde que mantidos os créditos ao desenvolvedor original.

👨‍💻 Autor
Desenvolvido com ❤️ usando Streamlit e Google Gemini.