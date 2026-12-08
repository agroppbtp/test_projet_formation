# mycode.py — version initiale (contient des défauts à trouver)


def division(a, b):
    """Divise a par b et retourne le résultat.

    Gère la division par zéro.
    """
    if b == 0:
        raise ValueError("Erreur : Division par zéro impossible.")
    return a / b


def factorielle(n):
    """Calcule la factorielle de n (récursif).

    Gère les entiers négatifs.
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("Erreur : n doit être un entier positif ou nul.")

    if n == 0 or n == 1:
        return 1
    return n * factorielle(n - 1)
