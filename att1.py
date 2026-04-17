with open("nome.fat", "r", encoding="utf-8") as f:
    conteudo = f.read()

resultado = []
i = 0
tamanho = len(conteudo)

while i < tamanho:
    atual = conteudo[i]
    prox = conteudo[i + 1] if i + 1 < tamanho else ""

    # Comentário //
    if atual == "/" and prox == "/":
        i += 2
        while i < tamanho and conteudo[i] != "\n":
            i += 1

    # Comentário /**/
    elif atual == "/" and prox == "*":
        i += 2
        while i + 1 < tamanho and not (conteudo[i] == "*" and conteudo[i + 1] == "/"):
            i += 1
        i += 2  # pula o */

    else:
        resultado.append(atual)
        i += 1

texto_sem_comentarios = "".join(resultado)

linhas_processadas = []

for linha in texto_sem_comentarios.splitlines():
    nova_linha = []
    em_espaco = False

    for c in linha:
        if c == " " or c == "\t":
            if not em_espaco:
                nova_linha.append(" ")
                em_espaco = True
        else:
            nova_linha.append(c)
            em_espaco = False

    linha_final = "".join(nova_linha).strip()

    if linha_final != "":
        linhas_processadas.append(linha_final)

conteudo_final = "\n".join(linhas_processadas)

with open("nome.esg", "w", encoding="utf-8") as f:
    f.write(conteudo_final)
    

#José Roberto 