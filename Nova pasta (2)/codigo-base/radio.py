def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""

    for faixa in faixas:
        if faixa["codigo"]==codigo:
            return faixa 
        return None

def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""

    total=0
    for faixa in faixas:
        if not faixa["toca"]:
            total += faixa ["mnt"]
    return total

def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""

    codigo = texto.strip().upper
    if not codigo:
        return "vazio"
    faixa = localizar(faixas, codigo)
    if faixa is None:
        return "n existe"
    if faixa ["toca"]:
        return "repetida"
    faixa ["toca"] = True
    return "tudo certo"

# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
# compara os codigos pra identificar a faixa
# 2. Total após o primeiro envio e motivo:
# diminui pq a faixa foi enviada
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# marcaria só a faixa que foi digitad