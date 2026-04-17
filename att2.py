with open("fonte.txt", "r", encoding="utf-8") as f:
    conteudo = f.read()

reservadas = {
    "start": "[start]",
    "end": "[end]",
    "var": "[var]",
    "read": "[read]",
    "write": "[write]",
    "if": "[if]",
    "then": "[then]",
    "(": "[(]",
    ")": "[)]",
    ";": "[;]",
    ":": "[:]"
}

logicos = {"AND", "OR", "NOT"}

tokens = []
i = 0
tam = len(conteudo)

while i < tam:
    c = conteudo[i]

    # Ignora espaços
    if c.isspace():
        i += 1
        continue

    # Frase entre aspas duplas
    if c == '"':
        i += 1
        while i < tam and conteudo[i] != '"':
            i += 1
        if i < tam:
            i += 1
        tokens.append("[fr]")
        continue

    # Identificadores / palavras reservadas / operadores lógicos
    if c.isalpha():
        inicio = i
        while i < tam and (conteudo[i].isalpha() or conteudo[i].isdigit() or conteudo[i] == "_"):
            i += 1

        palavra = conteudo[inicio:i]

        if palavra in reservadas:
            tokens.append(reservadas[palavra])
        elif palavra in logicos:
            tokens.append("[ol]")
        else:
            tokens.append("[id]")
        continue

    # Números
    if c.isdigit():
        while i < tam and conteudo[i].isdigit():
            i += 1
        tokens.append("[nu]")
        continue

    # Operadores relacionais
    if c in "><=":
        tokens.append("[or]")
        i += 1
        continue

    # Operadores matemáticos
    if c in "*/-":
        tokens.append("[om]")
        i += 1
        continue

    # Símbolos reservados isolados
    if c in reservadas:
        tokens.append(reservadas[c])
        i += 1
        continue

    # Qualquer outro caractere é ignorado
    i += 1

with open("tokens.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(tokens))
    
    
#José Roberto 