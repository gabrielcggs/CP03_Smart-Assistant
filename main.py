from src.guardrails import GuardrailSystem
from src.chain import AssistantChain
from src.evaluator import executar_avaliacao


def modo_interativo():
    guard = GuardrailSystem()
    chain = AssistantChain()

    print("=== ChargeGrid Smart Assistant ===")

    while True:
        texto = input("\nDigite sua solicitação: ")

        if texto.lower() == "sair":
            break

        seguro, motivo = guard.validar_input(texto)

        if not seguro:
            print(f"[BLOQUEADO] {motivo}")
            continue

        try:
            etapa1 = chain.etapa1_classificar(texto)
            etapa2 = chain.etapa2_processar(etapa1, texto)
            etapa3 = chain.etapa3_responder(etapa2)

            seguro_output, motivo_output = guard.validar_output(
                etapa3.resposta
            )

            if not seguro_output:
                print(f"[OUTPUT BLOQUEADO] {motivo_output}")
                continue

            print("\n=== RESPOSTA ===")
            print(etapa3.model_dump_json(indent=4, ensure_ascii=False))

        except Exception as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    modo = input(
        "Digite 1 para modo interativo ou 2 para avaliação: "
    )

    if modo == "1":
        modo_interativo()

    elif modo == "2":
        executar_avaliacao()