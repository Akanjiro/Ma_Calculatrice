from core import calcul


def fmt(x: float) -> str:
    s = f"{x: 8f}"
    s = s.rstrip("0").rstrip(".")
    return s or "0"

if __name__ == "__main__":
    try:
        op = input("Opérateur (+ - * /) ").strip()
        n1 = float(input("Entrez un nombre ").strip().replace(",","."))
        n2 = float(input("Entrez un second ").strip().replace(",","."))
        res = calcul(n1, op, n2)
        print(f"{fmt(n1)} {op}{fmt(n2)} = {fmt(res)}")
    except ValueError as e:
        print("Entrée invalide : ", e)
    except ZeroDivisionError:
        print("Erreur : division par zéro ")

