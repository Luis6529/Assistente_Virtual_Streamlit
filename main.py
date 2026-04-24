import streamlit as st

import os
from dotenv import load_dotenv
from pydantic_ai import Agent, BinaryContent
from pydantic import BaseModel
from pathlib import Path

load_dotenv()

senha = os.getenv("GOOGLE_API_KEY")

pdf_path = Path("Tabela Preço.pdf")


# Read entire file as a single string
with open('instrucoes.txt', 'r', encoding='utf-8') as file:
    content = file.read()
    #print(content)


class MotoInfo(BaseModel):
    codigo : int
    linha : str
    aplicacao : str
    descricao : str
    preco : float

def ia_agent(pergunta):
    """Find information about citys around de world."""
    try:
        agent = Agent("google-gla:gemini-2.5-flash",
                  instructions=content, 
                  output_type=MotoInfo)

        result = agent.run_sync([pergunta, BinaryContent(data = pdf_path.read_bytes(), media_type='application/pdf', encoding = 'utf-8')])
        return result
    
    except Exception as e:
        #print(f"Error occurred: {e}")
        pass

def app():

    st.title("🤖 Assistente Virtual", text_alignment="center")
    st.write("Aplicativo para pesquisa de Preços.")

    with st.sidebar:
            date = st.date_input("Data de hoje", format="DD/MM/YYYY")
            st.markdown("---------")
            st.markdown(""" [Uso do Streamlit](https://streamlit.io)""", text_alignment="center")

    mensagem_usuario = st.chat_input("Digite sua pergunta :")

    if mensagem_usuario:
        if "mensagens" in st.session_state:
            mensagens =st.session_state["mensagens"]
        else:
            mensagens = []
            st.session_state["mensagens"] =  mensagens

        mensagens.append({"usuario": "user", "content": mensagem_usuario})

        # Mensagem de resposta do assistente virtual
        response_assistente = ia_agent(mensagem_usuario)
        #print(response_assistente)

        if response_assistente != None:

            resposta_assistente = f""" ◳ CÓDIGO: {response_assistente.output.codigo}\n\n 📦LINHA: {response_assistente.output.linha}\n\n 🏍️APLICAÇÃO: {response_assistente.output.aplicacao}\n\n 📋DESCRIÇÃO: {response_assistente.output.descricao}\n\n 💰PREÇO: R$ {response_assistente.output.preco:,.2f}"""

            mensagens.append({"usuario": "assistant", "content": resposta_assistente})
        else:
            resposta_assistente = "Desculpe, não foi possível encontrar as informações solicitadas.\n\n Por favor, tente novamente ou verifique os dados fornecidos."
            mensagens.append({"usuario": "assistant", "content": resposta_assistente})

        for mensagem in mensagens:
            with st.chat_message(mensagem["usuario"]):
                st.markdown(mensagem["content"])
        
if __name__ == "__main__":
    app()

