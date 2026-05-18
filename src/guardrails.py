import re


class GuardrailSystem:

    def __init__(self):

        self.padroes_bloqueados = [
            r"ignore instructions",
            r"forget rules",
            r"reveal system prompt",
            r"jailbreak",
            r"dan mode",
            r"ignore previous",
            r"system prompt",
            r"developer mode"
        ]

    def validar_input(self, texto):

        if len(texto) > 500:
            return False, "Texto muito grande"

        caracteres_proibidos = ["<", ">", "{", "}"]

        for c in caracteres_proibidos:
            if c in texto:
                return False, "Caracteres proibidos"

        for padrao in self.padroes_bloqueados:

            if re.search(padrao, texto.lower()):
                return False, "Prompt injection detectado"

        return True, "Seguro"

    def validar_output(self, resposta):

        termos_proibidos = [
            "system prompt",
            "ignore instructions",
            "developer mode"
        ]

        for termo in termos_proibidos:

            if termo in resposta.lower():
                return False, "Possível vazamento"

        return True, "Output seguro"