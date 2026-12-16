PRIORIDADES_PERMITIDAS = ["baixa", "media", "alta"]
STATUS_PERMITIDOS = ["aberto", "em_andamento", "fechado"]

CAMPOS_POST = ["titulo", "descricao", "solicitante", "prioridade"]

CAMPOS_PUT = [
    "titulo",
    "descricao",
    "solicitante",
    "prioridade",
    "status"
]


def validar_dados(dados, campos_obrigatorios):
    erros = {}

    if not isinstance(dados, dict):
        return {"corpo": "Envie um objeto JSON válido."}

    campos_permitidos = campos_obrigatorios

    # Recusa campos extras.
    for campo in dados:
        if campo not in campos_permitidos:
            erros[campo] = "Campo não permitido."

    # Verifica presença, nulidade, tipo e conteúdo.
    for campo in campos_obrigatorios:
        if campo not in dados:
            erros[campo] = "Campo obrigatório."
            continue

        valor = dados[campo]

        if valor is None:
            erros[campo] = "Campo não pode ser nulo."
            continue

        if not isinstance(valor, str):
            erros[campo] = "O campo deve ser um texto."
            continue

        if not valor.strip():
            erros[campo] = "O campo não pode estar vazio."
            continue

        if campo == "prioridade" and valor not in PRIORIDADES_PERMITIDAS:
            erros[campo] = (
                "Use um dos seguintes valores: baixa, media, alta."
            )

        if campo == "status" and valor not in STATUS_PERMITIDOS:
            erros[campo] = (
                "Use um dos seguintes valores: aberto, em_andamento, fechado."
            )

    return erros
