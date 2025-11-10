def addition(a: float, b: float) -> float:
    """Retourne la somme de a et b."""
    return a + b


def soustraction(a: float, b: float) -> float:
    """Retourne la différence a - b."""
    return a - b


def multiplication(a: float, b: float) -> float:
    """Retourne le produit a * b."""
    return a * b


def division(a: float, b: float) -> float:
    """Retourne le quotient a / b. Lève une erreur si b vaut 0."""
    if b == 0:
        raise ZeroDivisionError("Division par zéro interdite !")
    return a / b


OPS = {
    "+": addition,
    "-": soustraction,
    "*": multiplication,
    "/": division,
}


def calcul(a: float, op: str, b: float) -> float:
    """
    Applique l'opération 'op' entre a et b.
    Lève ValueError si l'opérateur n'est pas reconnu.
    """
    if op not in OPS:
        raise ValueError(f"Opérateur invalide : {op}")
    fonction = OPS[op]
    return fonction(a, b)
