# CP03_Smart-Assistant
# ⚡ ChargeGrid Smart Assistant — CP03

## 👨‍💻 Integrantes do Grupo

Gabriel Camarosani Gouvea Gonçalves da Silva RM: 569189

Gustavo Lima Andrade Santos RM: 571709

Lucas Seiji Hummel RM: 569673

Pedro Souza Castro RM: 569311

Bruno Yudi Moritaka Kanashiro RM: 571776

---

# ⚙️ Instalação

## 1️⃣ Clonar o repositório

```bash
git clone <url-do-repositorio>
```

## 2️⃣ Entrar na pasta do projeto

```bash
cd CP03_Smart-Assistant
```

## 3️⃣ Criar ambiente virtual

```bash
python -m venv .venv
```

## 4️⃣ Ativar ambiente virtual

### Windows

```bash
.venv\\Scripts\\activate
```

### Linux/Mac

```bash
source .venv/bin/activate
```

## 5️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

---

# 🔧 Configuração

Criar um arquivo `.env` na raiz do projeto:

```env
OLLAMA_API_KEY=SUA_CHAVE
```

O modelo utilizado pode ser alterado no arquivo `llm_client.py`.

Modelo atual:

```python
MODEL_NAME = "gpt-oss:120b"
```

---

# ▶️ Execução

Executar o projeto:

```bash
python main.py
```

Ao iniciar:

```text
1 = modo interativo
2 = avaliação automática
```

---

# 💬 Exemplos de Uso

## Reclamação

Entrada:

```text
Meu carregador parou de funcionar
```

Saída:

```json
{
  "resposta": "Foi identificado um problema no carregador. Recomendamos verificar conexão elétrica, cabo e reiniciar o equipamento.",
  "confianca": "alta",
  "acao_sugerida": "Encaminhar suporte técnico"
}
```

---

## Dúvida

Entrada:

```text
Quanto custa 1 hora de carregamento?
```

Saída:

```json
{
  "resposta": "O custo médio de 1 hora de carregamento varia entre R$5 e R$20.",
  "confianca": "alta",
  "acao_sugerida": "Responder automaticamente ao usuário"
}
```

---

## Elogio

Entrada:

```text
Excelente atendimento
```

Saída:

```json
{
  "resposta": "Agradecemos pelo feedback positivo sobre o sistema ChargeGrid.",
  "confianca": "alta",
  "acao_sugerida": "Registrar feedback positivo"
}
```
