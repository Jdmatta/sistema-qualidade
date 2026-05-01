# =============================================================================
# SISTEMA DE CONTROLE DE PRODUCAO E QUALIDADE
# Linha de Montagem Industrial - Prototipo em Python
# =============================================================================

# ---------- ESTRUTURAS DE DADOS ----------
pecas = []
caixas = []
caixa_atual = []
CAPACIDADE_CAIXA = 10

# ---------- CRITERIOS DE QUALIDADE ----------
PESO_MIN = 95
PESO_MAX = 105
CORES_ACEITAS = ["azul", "verde"]
COMP_MIN = 10
COMP_MAX = 20


# ---------- FUNCOES ----------

def avaliar_peca(peso, cor, comprimento):
    motivos = []

    if not (PESO_MIN <= peso <= PESO_MAX):
        motivos.append("Peso fora do padrao ({}g | esperado: {}g a {}g)".format(peso, PESO_MIN, PESO_MAX))

    if cor.lower() not in CORES_ACEITAS:
        motivos.append("Cor invalida ('{}' | aceitas: azul ou verde)".format(cor))

    if not (COMP_MIN <= comprimento <= COMP_MAX):
        motivos.append("Comprimento fora do padrao ({}cm | esperado: {}cm a {}cm)".format(comprimento, COMP_MIN, COMP_MAX))

    if motivos:
        return "reprovada", motivos
    return "aprovada", []


def cadastrar_peca():
    global caixa_atual

    print("\n" + "-" * 40)
    print("  CADASTRAR NOVA PECA")
    print("-" * 40)

    id_peca = input("  ID da peca: ").strip()
    if not id_peca:
        print("  [ERRO] ID nao pode ser vazio.")
        return

    if any(p["id"] == id_peca for p in pecas):
        print("  [ERRO] Peca '{}' ja cadastrada.".format(id_peca))
        return

    try:
        peso = float(input("  Peso (g): "))
    except ValueError:
        print("  [ERRO] Peso invalido. Digite um numero.")
        return

    cor = input("  Cor: ").strip()

    try:
        comprimento = float(input("  Comprimento (cm): "))
    except ValueError:
        print("  [ERRO] Comprimento invalido. Digite um numero.")
        return

    status, motivos = avaliar_peca(peso, cor, comprimento)

    peca = {
        "id": id_peca,
        "peso": peso,
        "cor": cor,
        "comprimento": comprimento,
        "status": status,
        "motivos": motivos
    }
    pecas.append(peca)

    print()
    if status == "aprovada":
        caixa_atual.append(id_peca)
        print("  [APROVADA] Peca '{}' adicionada a caixa atual ({}/{}).".format(
            id_peca, len(caixa_atual), CAPACIDADE_CAIXA))

        if len(caixa_atual) == CAPACIDADE_CAIXA:
            numero_caixa = len(caixas) + 1
            caixas.append({"numero": numero_caixa, "pecas": list(caixa_atual)})
            print("  [CAIXA {} FECHADA] {} pecas embaladas!".format(numero_caixa, CAPACIDADE_CAIXA))
            caixa_atual = []
    else:
        print("  [REPROVADA] Peca '{}' nao passou na avaliacao:".format(id_peca))
        for m in motivos:
            print("    - " + m)


def listar_pecas():
    print("\n" + "-" * 40)
    print("  PECAS APROVADAS")
    print("-" * 40)

    aprovadas = [p for p in pecas if p["status"] == "aprovada"]
    if not aprovadas:
        print("  Nenhuma peca aprovada ainda.")
    else:
        for p in aprovadas:
            print("  ID: {:<8} | Peso: {}g | Cor: {:<6} | Comprimento: {}cm".format(
                p["id"], p["peso"], p["cor"], p["comprimento"]))

    print("\n" + "-" * 40)
    print("  PECAS REPROVADAS")
    print("-" * 40)

    reprovadas = [p for p in pecas if p["status"] == "reprovada"]
    if not reprovadas:
        print("  Nenhuma peca reprovada.")
    else:
        for p in reprovadas:
            print("  ID: {:<8} | {}".format(p["id"], " | ".join(p["motivos"])))


def remover_peca():
    global caixa_atual

    print("\n" + "-" * 40)
    print("  REMOVER PECA")
    print("-" * 40)

    id_peca = input("  ID da peca a remover: ").strip()

    peca = next((p for p in pecas if p["id"] == id_peca), None)
    if not peca:
        print("  [ERRO] Peca '{}' nao encontrada.".format(id_peca))
        return

    pecas.remove(peca)

    if id_peca in caixa_atual:
        caixa_atual.remove(id_peca)
        print("  Peca removida da caixa atual tambem.")

    print("  [OK] Peca '{}' removida com sucesso.".format(id_peca))


def listar_caixas():
    print("\n" + "-" * 40)
    print("  CAIXAS FECHADAS")
    print("-" * 40)

    if not caixas:
        print("  Nenhuma caixa fechada ainda.")
    else:
        for c in caixas:
            print("  Caixa {:>2}: {} pecas | IDs: {}".format(
                c["numero"], len(c["pecas"]), ", ".join(c["pecas"])))

    print()
    if caixa_atual:
        print("  Caixa em aberto: {}/{} pecas | IDs: {}".format(
            len(caixa_atual), CAPACIDADE_CAIXA, ", ".join(caixa_atual)))
    else:
        print("  Nenhuma caixa em aberto no momento.")


def gerar_relatorio():
    total = len(pecas)
    aprovadas = [p for p in pecas if p["status"] == "aprovada"]
    reprovadas = [p for p in pecas if p["status"] == "reprovada"]
    taxa = (len(aprovadas) / total * 100) if total > 0 else 0

    print("\n" + "=" * 50)
    print("       RELATORIO FINAL DE PRODUCAO")
    print("=" * 50)
    print("  Total de pecas cadastradas : {}".format(total))
    print("  Total de pecas aprovadas   : {}".format(len(aprovadas)))
    print("  Total de pecas reprovadas  : {}".format(len(reprovadas)))
    print("  Caixas fechadas            : {}".format(len(caixas)))
    print("  Pecas na caixa atual       : {}/{}".format(len(caixa_atual), CAPACIDADE_CAIXA))
    print("  Taxa de aprovacao          : {:.1f}%".format(taxa))

    if reprovadas:
        print("\n  -- MOTIVOS DE REPROVACAO --")
        motivos_count = {}
        for p in reprovadas:
            for m in p["motivos"]:
                tipo = m.split("(")[0].strip()
                motivos_count[tipo] = motivos_count.get(tipo, 0) + 1
        for tipo, count in motivos_count.items():
            print("    - {}: {} peca(s)".format(tipo, count))

    print("=" * 50)


# ---------- MENU PRINCIPAL ----------

def exibir_menu():
    print("\n" + "=" * 40)
    print("  SISTEMA DE QUALIDADE")
    print("  Linha de Montagem Industrial")
    print("=" * 40)
    print("  1. Cadastrar nova peca")
    print("  2. Listar pecas aprovadas/reprovadas")
    print("  3. Remover peca cadastrada")
    print("  4. Listar caixas fechadas")
    print("  5. Gerar relatorio final")
    print("  0. Sair")
    print("=" * 40)


def main():
    print("\n  Bem-vindo ao Sistema de Controle de Qualidade!")

    while True:
        exibir_menu()
        opcao = input("  Escolha uma opcao: ").strip()

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas()
        elif opcao == "5":
            gerar_relatorio()
        elif opcao == "0":
            print("\n  Encerrando o sistema. Ate logo!\n")
            break
        else:
            print("  [ERRO] Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    main()
