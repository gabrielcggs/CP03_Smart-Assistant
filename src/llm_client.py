import os
from ollama import Client
from dotenv import load_dotenv

load_dotenv()

client = Client(
    host="https://ollama.com",
    headers={
        'Authorization': 'Bearer ' + os.getenv('OLLAMA_API_KEY')
    }
)

MODEL_NAME = "gpt-oss:120b"


def gerar_resposta(prompt):

    try:

        resposta = client.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "num_predict": 150,
                "temperature": 0.2
            },
            stream=False
        )

        conteudo = resposta['message']['content'].strip()

        return conteudo[:800]

    except Exception as e:

        return f"Erro: {e}"