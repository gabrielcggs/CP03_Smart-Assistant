PROMPT_CLASSIFICACAO = """
Você é um classificador de solicitações para eletropostos.

Analise o texto do usuário.

Retorne APENAS um JSON válido.

O JSON DEVE conter obrigatoriamente:

{{
  "tipo": "reclamacao|duvida|elogio|sugestao",
  "urgencia": "alta|media|baixa",
  "tema": "tema principal da solicitação"
}}

NÃO explique.
NÃO escreva texto fora do JSON.

Texto:
{texto}
"""
PROMPT_RECLAMACAO = """Você recebeu uma reclamação.

Extraia:
- problema
- equipamento
- gravidade

Retorne APENAS JSON.

Texto:
{texto}"""


PROMPT_DUVIDA = """
Você é um especialista em carregadores elétricos.

Responda de forma:
- curta
- objetiva
- profissional
- no máximo 5 linhas

Texto:
{texto}
"""

PROMPT_ELOGIO = """Gere uma resposta simpática de agradecimento.

Texto:
{texto}"""


PROMPT_RESPOSTA_FINAL = """Gere uma resposta final profissional.

Dados:
{dados}

Retorne APENAS JSON."""