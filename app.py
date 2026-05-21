import streamlit as st
import requests
import json

st.set_page_config(
    page_title="Cyber AI Assistant",
    layout="wide"
)

OLLAMA_URL = "http://localhost:11434/api/generate"


def analyze_logs(logs, model="llama3.2"):

    prompt = f"""
Você é um analista SOC especializado em cibersegurança.

Analise os logs abaixo e responda de forma organizada.

Explique:
1. O que aconteceu
2. Possível ameaça
3. Nível de risco
4. Recomendações

Logs:
{logs}
"""

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return data.get("response", "Sem resposta da IA.")


def main():

    st.title("🛡️ Cyber AI Assistant")

    st.markdown("""
Analisador de logs com IA local usando Ollama.

Projeto final da Kensei AI Foundations 2026.
""")

    with st.sidebar:
        st.header("Configurações")

        model = st.selectbox(
            "Modelo Ollama",
            ["llama3.2"],
            index=0
        )

    sample_logs = """May 21 10:15:32 host sshd[1234]: Failed password for invalid user admin from 203.0.113.45 port 54421 ssh2
May 21 10:15:33 host sshd[1234]: Failed password for invalid user admin from 203.0.113.45 port 54421 ssh2
May 21 10:15:34 host sshd[1234]: Accepted password for root from 198.51.100.12 port 42311 ssh2"""

    logs = st.text_area(
        "Logs de segurança",
        value=sample_logs,
        height=300
    )

    uploaded_file = st.file_uploader(
        "Ou envie um arquivo .txt",
        type=["txt"]
    )

    if uploaded_file is not None:
        logs = uploaded_file.read().decode("utf-8")
        st.text_area(
            "Conteúdo do arquivo",
            value=logs,
            height=300
        )

    if st.button("Analisar"):

        if not logs.strip():
            st.warning("Cole ou envie logs para análise.")

        else:

            with st.spinner("IA analisando logs..."):

                try:

                    result = analyze_logs(logs, model)

                    st.success("Análise concluída")

                    st.subheader("📋 Resultado da análise")

                    st.write(result)

                    st.download_button(
                        label="⬇️ Baixar análise",
                        data=result,
                        file_name="analise_logs.txt",
                        mime="text/plain"
                    )

                except Exception as e:

                    st.error(f"Erro ao chamar Ollama: {e}")


if __name__ == "__main__":
    main()