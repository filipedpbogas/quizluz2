import os

# Lista de perguntas (a nossa estrutura de dados)
perguntas_luz = [
    {
        "pergunta": "Segundo as leis da reflexão, se o ângulo de incidência é de 30º, qual é o valor do ângulo de reflexão?",
        "opcoes": ["15º", "30º", "60º", "90º"],
        "correta": 1,
        "explicacao": "A 2ª Lei da Reflexão diz que o ângulo de incidência (i) é sempre igual ao ângulo de reflexão (r)."
    },
    {
        "pergunta": "O que acontece ao raio de luz quando passa do Ar para o Vidro (meio mais denso)?",
        "opcoes": ["Aproxima-se da normal", "Afasta-se da normal", "Mantém a trajetória", "É absorvido"],
        "correta": 0,
        "explicacao": "Ao passar para um meio mais denso, a luz abranda e o raio aproxima-se da linha normal."
    }
]

def correr_quiz():
    pontuacao = 0
    total = len(perguntas_luz)

    print("--- QUIZ DE ÓTICA - 8.º ANO ---")
    
    for i, p in enumerate(perguntas_luz):
        print(f"\nPergunta {i+1}: {p['pergunta']}")
        
        # Mostrar opções
        for idx, opcao in enumerate(p['opcoes']):
            print(f"{idx}) {opcao}")
        
        # Validar resposta
        try:
            resposta = int(input("\nEscolha a opção (0, 1, 2, 3): "))
            
            if resposta == p['correta']:
                print("✅ CORRETO!")
                pontuacao += 1
            else:
                print(f"❌ ERRADO. A resposta correta era a opção {p['correta']}.")
            
            print(f"Nota: {p['explicacao']}")
            
        except ValueError:
            print("Entrada inválida! Por favor, digita apenas o número da opção.")

    print("\n" + "="*30)
    print(f"FIM DO QUIZ! Pontuação final: {pontuacao}/{total}")
    print("="*30)

if __name__ == "__main__":
    correr_quiz()
    import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

st.set_page_config(page_title="Quiz de Ótica - 8.º Ano", page_icon="💡")

# URL da tua Google Sheet (COLA O TEU LINK AQUI)
URL_DA_FOLHA = "https://docs.google.com/spreadsheets/d/TEU_ID_AQUI/edit?usp=sharing"

# Estabelecer conexão
conn = st.connection("gsheets", type=GSheetsConnection)

st.title("💡 Questionário: A Luz (8.º Ano)")

# Perguntas
perguntas = [
    {"id": 1, "p": "Ângulo de incidência = 30º, qual o de reflexão?", "opts": ["15º", "30º", "60º"], "corr": "30º"},
    {"id": 2, "p": "Lente para Miopia?", "opts": ["Convergente", "Divergente", "Opaca"], "corr": "Divergente"}
]

with st.form("quiz_form"):
    respostas = {}
    for p in perguntas:
        respostas[p['id']] = st.radio(p['p'], p['opts'], key=p['id'])
    
    nome_aluno = st.text_input("Teu Nome Completo:")
    botao = st.form_submit_button("Submeter")

if botao:
    if nome_aluno:
        # Calcular pontuação
        certas = sum(1 for p in perguntas if respostas[p['id']] == p['corr'])
        resultado_final = f"{certas}/{len(perguntas)}"
        
        # Enviar para o Google Sheets
        try:
            # Lê os dados atuais
            dados_existentes = conn.read(spreadsheet=URL_DA_FOLHA)
            # Cria a nova linha
            nova_linha = pd.DataFrame([{"Nome": nome_aluno, "Pontuacao": resultado_final}])
            # Junta e atualiza
            dados_atualizados = pd.concat([dados_existentes, nova_linha], ignore_index=True)
            conn.update(spreadsheet=URL_DA_FOLHA, data=dados_atualizados)
            
            st.success(f"Parabéns {nome_aluno}! O teu resultado ({resultado_final}) foi enviado ao professor.")
        except Exception as e:
            st.error("Erro ao enviar para a folha de cálculo. Tenta novamente.")
    else:
        st.warning("Escreve o teu nome!")