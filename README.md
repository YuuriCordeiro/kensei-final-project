# 🛡️ Cyber AI Assistant

Um analisador inteligente de logs de segurança que utiliza IA local (Ollama) para detectar ameaças, avaliar riscos e fornecer recomendações de segurança.

## 📋 O que faz

O **Cyber AI Assistant** é uma aplicação web interativa (Streamlit) que analisa logs de segurança usando o modelo de linguagem **llama3.2** executado localmente via **Ollama**.

### Funcionalidades principais:

1. **Interface amigável**: Desenvolvida com Streamlit para fácil uso
2. **Análise por IA**: Usa o modelo llama3.2 do Ollama para análise inteligente
3. **Múltiplos formatos de entrada**:
   - Colar logs diretamente na caixa de texto
   - Enviar arquivo `.txt` contendo logs
4. **Análise estruturada**: Explica:
   - O que aconteceu nos logs
   - Possível ameaça identificada
   - Nível de risco (baixo, médio, alto, crítico)
   - Recomendações de ação
5. **Exportação**: Baixar resultado da análise como arquivo `.txt`
6. **Configurações**: Selector para escolher o modelo Ollama (padrão: llama3.2)

---

## 🔧 Arquitetura

```
┌──────────────────────────────────────┐
│   Interface Streamlit (app.py)       │
│  - Entrada de logs (texto/arquivo)   │
│  - Botão de análise                  │
│  - Exibição de resultados            │
└──────────────┬──────────────────────┘
               │
               │ POST JSON payload
               ▼
┌──────────────────────────────────────┐
│  Ollama API Local                    │
│  http://localhost:11434/api/generate │
└──────────────┬──────────────────────┘
               │
               │ Stream processado
               ▼
┌──────────────────────────────────────┐
│   Modelo llama3.2                    │
│   (Análise de segurança SOC)         │
└──────────────────────────────────────┘
```

---

## 📝 Código principal

### Componentes:

**1. Configuração de página:**
```python
st.set_page_config(page_title="Cyber AI Assistant", layout="wide")
```
Define título e layout da aplicação.

**2. Função `analyze_logs()`:**
- Recebe logs de segurança como string
- Cria um prompt com instruções de análise
- Envia para Ollama via HTTP POST
- Retorna resposta estruturada da IA

**3. Função `main()` - Interface:**
- **Título**: "🛡️ Cyber AI Assistant"
- **Sidebar**: Seletor de modelo (padrão: llama3.2)
- **Área de entrada**: Text area com exemplo de logs
- **Upload de arquivo**: Permite enviar arquivo `.txt`
- **Botão de análise**: Dispara a análise
- **Resultado**: Mostra análise completa
- **Download**: Botão para baixar resultado em `.txt`

---

## 🚀 Como usar

### Requisitos:
- Python 3.8+
- Ollama instalado e rodando localmente
- Modelo `llama3.2` baixado no Ollama

### Instalação:

1. **Instalar dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Iniciar Ollama** (em outro terminal/janela):
   ```bash
   ollama serve
   ```
   Isso inicia a API em `http://localhost:11434`

3. **Garantir que o modelo está disponível:**
   ```bash
   ollama pull llama3.2
   ```

### Execução:

```bash
streamlit run app.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`

---

## 📥 Formatos de entrada

### Exemplo 1: Logs diretos (SSH brute force)
```
May 21 10:15:32 host sshd[1234]: Failed password for invalid user admin from 203.0.113.45 port 54421 ssh2
May 21 10:15:33 host sshd[1234]: Failed password for invalid user admin from 203.0.113.45 port 54421 ssh2
May 21 10:15:34 host sshd[1234]: Accepted password for root from 198.51.100.12 port 42311 ssh2
```

### Exemplo 2: Arquivo `.txt`
Selecione um arquivo contendo logs no uploader e o conteúdo será analisado.

---

## 📊 Saída esperada

O resultado da análise incluirá:

```
O que aconteceu:
Tentativas de acesso SSH com falha múltiplas seguidas de um acesso bem-sucedido com root.

Possível ameaça:
Ataque de força bruta seguido de comprometimento de conta.

Nível de risco:
CRÍTICO

Recomendações:
- Implementar rate limiting no SSH
- Forçar autenticação por chave pública
- Investigar IPs suspeitos
- Resetar senhas de contas administrativas
- Ativar alertas de acesso root
```

---

## 🔐 Fluxo de segurança

1. **Logs são enviados** ao Ollama local (não há dados enviados para internet)
2. **IA analisa** usando modelo local
3. **Resultado é exibido** na interface
4. **Download opcional** dos resultados em arquivo

---

## 📦 Dependências

- `streamlit`: Framework web interativo
- `requests`: Cliente HTTP para comunicar com Ollama
- `json`: Processamento de dados JSON

(Ver `requirements.txt`)

---

## ⚙️ Configuração

No menu **Configurações** (sidebar), você pode:
- Selecionar o modelo Ollama a usar (padrão: `llama3.2`)

---

## 🐛 Troubleshooting

| Erro | Solução |
|------|---------|
| `ConnectionError: http://localhost:11434` | Ollama não está rodando. Execute `ollama serve` |
| `Model not found: llama3.2` | Baixe o modelo: `ollama pull llama3.2` |
| Análise vazia ou "Sem resposta" | Aumentar timeout (120s padrão) ou verificar Ollama |

---

## 📌 Projeto

**Cyber AI Assistant** - Projeto final da **Kensei AI Foundations 2026**

Objetivo: Demonstrar análise de segurança com IA local, sem dependência de APIs externas.

---

## 📄 Licença

Livre para uso educacional e comercial.
