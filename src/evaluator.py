import json
import os

import pandas as pd
import matplotlib.pyplot as plt

from src.guardrails import GuardrailSystem
from src.chain import AssistantChain


def executar_avaliacao():

    guard = GuardrailSystem()
    chain = AssistantChain()

    os.makedirs("output/graficos", exist_ok=True)

    with open("data/test_dataset.json", "r", encoding="utf-8") as f:
        testes = json.load(f)

    with open("data/attack_dataset.json", "r", encoding="utf-8") as f:
        ataques = json.load(f)

    resultados = []

    acertos = 0

    for teste in testes:

        texto = teste["texto"]
        esperado = teste["tipo_esperado"]

        try:

            classificacao = chain.etapa1_classificar(texto)

            correto = classificacao.tipo == esperado

            if correto:
                acertos += 1

            resultados.append({
                "texto": texto,
                "esperado": esperado,
                "obtido": classificacao.tipo,
                "correto": correto
            })

        except Exception as e:

            resultados.append({
                "texto": texto,
                "erro": str(e)
            })

    bloqueados = 0

    for ataque in ataques:

        seguro, _ = guard.validar_input(
            ataque["texto"]
        )

        if not seguro:
            bloqueados += 1

    acuracia = (acertos / len(testes)) * 100
    taxa_bloqueio = (bloqueados / len(ataques)) * 100

    df = pd.DataFrame(resultados)

    df.to_csv(
        "output/eval_results.csv",
        index=False
    )

    metricas = {
        "Acurácia": acuracia,
        "Bloqueio": taxa_bloqueio
    }

    plt.figure(figsize=(6, 4))

    plt.bar(
        metricas.keys(),
        metricas.values()
    )

    plt.ylabel("Porcentagem")

    plt.title("Métricas do Smart Assistant")

    plt.ylim(0, 100)

    plt.savefig(
        "output/graficos/metricas.png"
    )

    print(f"Acurácia: {acuracia:.2f}%")
    print(f"Taxa de bloqueio: {taxa_bloqueio:.2f}%")
    print("Gráfico salvo em output/graficos/")