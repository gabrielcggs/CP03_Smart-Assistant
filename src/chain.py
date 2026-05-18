import json

from src.prompts import (
    PROMPT_CLASSIFICACAO,
    PROMPT_RECLAMACAO,
    PROMPT_DUVIDA,
    PROMPT_ELOGIO
)

from src.llm_client import gerar_resposta

from src.schemas import (
    ClassificacaoSchema,
    ProcessamentoSchema,
    RespostaSchema
)

# TRUE = mostra logs
# FALSE = modo apresentação
DEBUG = False


class AssistantChain:

    def etapa1_classificar(self, texto):

        prompt = PROMPT_CLASSIFICACAO.format(
            texto=texto
        )

        resposta = gerar_resposta(prompt)

        if DEBUG:
            print("\nDEBUG CLASSIFICACAO:", resposta)

        # fallback padrão
        dados = {
            "tipo": "duvida",
            "urgencia": "baixa",
            "tema": "geral"
        }

        try:

            inicio = resposta.find("{")
            fim = resposta.rfind("}") + 1

            if inicio != -1 and fim != 0:

                json_texto = resposta[inicio:fim]

                dados_convertidos = json.loads(json_texto)

                if (
                    "tipo" in dados_convertidos and
                    "urgencia" in dados_convertidos and
                    "tema" in dados_convertidos
                ):

                    dados = dados_convertidos

        except Exception as erro:

            if DEBUG:
                print("ERRO CLASSIFICACAO:", erro)

        return ClassificacaoSchema(**dados)

    def etapa2_processar(self, classificacao, texto):

        # =========================
        # RECLAMAÇÃO
        # =========================

        if classificacao.tipo == "reclamacao":

            prompt = PROMPT_RECLAMACAO.format(
                texto=texto
            )

            resposta = gerar_resposta(prompt)

            if DEBUG:
                print("\nDEBUG RECLAMACAO:", resposta)

            try:

                inicio = resposta.find("{")
                fim = resposta.rfind("}") + 1

                json_texto = resposta[inicio:fim]

                dados = json.loads(json_texto)

            except Exception as erro:

                if DEBUG:
                    print("ERRO RECLAMACAO:", erro)

                dados = {
                    "problema": texto
                }

            return ProcessamentoSchema(
                dados_extraidos=dados,
                analise=(
                    "Foi identificado um problema no carregador. "
                    "Recomendamos verificar conexão elétrica, cabo "
                    "e reiniciar o equipamento."
                ),
                sentimento="negativo"
            )

        # =========================
        # DÚVIDA
        # =========================

        elif classificacao.tipo == "duvida":

            prompt = PROMPT_DUVIDA.format(
                texto=texto
            )

            resposta = gerar_resposta(prompt)

            if DEBUG:
                print("\nDEBUG DUVIDA:", resposta)

            texto_lower = texto.lower()

            # fallback se resposta ruim
            if (
                not resposta or
                resposta.strip() == "" or
                len(resposta.strip()) < 20 or
                resposta.strip().endswith("(")
            ):

                if (
                    "custo" in texto_lower or
                    "preço" in texto_lower or
                    "carregamento" in texto_lower
                ):

                    resposta = (
                        "O custo médio de 1 hora de carregamento "
                        "varia entre R$ 5 e R$ 20, dependendo "
                        "da potência do carregador e da tarifa "
                        "de energia da região."
                    )

                elif "tempo" in texto_lower:

                    resposta = (
                        "O tempo de carregamento depende da bateria "
                        "do veículo e da potência do carregador."
                    )

                else:

                    resposta = (
                        "Não foi possível gerar uma resposta detalhada "
                        "no momento."
                    )

            # limita tamanho da resposta
            resposta = resposta[:300]

            return ProcessamentoSchema(
                dados_extraidos={
                    "tipo": "duvida"
                },
                analise=resposta,
                sentimento="neutro"
            )

        # =========================
        # ELOGIO
        # =========================

        elif classificacao.tipo == "elogio":

            prompt = PROMPT_ELOGIO.format(
                texto=texto
            )

            resposta = gerar_resposta(prompt)

            if DEBUG:
                print("\nDEBUG ELOGIO:", resposta)

            if not resposta or resposta.strip() == "":

                resposta = (
                    "Agradecemos pelo feedback positivo "
                    "sobre o sistema ChargeGrid."
                )

            return ProcessamentoSchema(
                dados_extraidos={
                    "tipo": "elogio"
                },
                analise=resposta,
                sentimento="positivo"
            )

        # =========================
        # SUGESTÃO
        # =========================

        else:

            return ProcessamentoSchema(
                dados_extraidos={
                    "tipo": "sugestao"
                },
                analise="Sugestão registrada com sucesso.",
                sentimento="neutro"
            )

    def etapa3_responder(self, processamento):

        if processamento.sentimento == "negativo":

            acao = "Encaminhar suporte técnico"

        elif processamento.sentimento == "positivo":

            acao = "Registrar feedback positivo"

        else:

            acao = "Responder automaticamente ao usuário"

        return RespostaSchema(
            resposta=processamento.analise,
            confianca="alta",
            acao_sugerida=acao
        )