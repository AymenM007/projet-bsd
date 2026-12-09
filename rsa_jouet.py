"""Partie A : RSA jouet, code a la main (pas de pow(m, e, n))."""


def verifier_e(e, phi):
    """Aucun nombre de 2 a e ne doit diviser a la fois e et phi."""
    for k in range(2, e + 1):
        if e % k == 0 and phi % k == 0:
            return False
    return True


def trouver_d(e, phi):
    """Essaie d = 1, 2, 3... jusqu'a (e * d) mod phi == 1."""
    d = 1
    while (e * d) % phi != 1:
        d += 1
        if d > phi:
            raise ValueError("pas d'inverse : e n'est pas valide pour ce phi")
    return d


def fabriquer_cles(p, q, e):
    """Retourne (n, phi, d) a partir de p, q et e."""
    n = p * q
    phi = (p - 1) * (q - 1)
    if n <= 25:
        raise ValueError("il faut n > 25")
    if not verifier_e(e, phi):
        raise ValueError("e n'est pas premier avec phi")
    return n, phi, trouver_d(e, phi)


def puissance_mod(m, e, n):
    """r = 1, puis e fois : r = (r * m) mod n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def chiffrer(m, e, n):
    return puissance_mod(m, e, n)


def dechiffrer(c, d, n):
    return puissance_mod(c, d, n)


# --- Mots : A = 0 ... Z = 25, une lettre = un nombre ---
def mot_vers_nombres(mot):
    return [ord(ch) - ord("A") for ch in mot.upper()]


def nombres_vers_mot(nombres):
    return "".join(chr(x + ord("A")) for x in nombres)


def chiffrer_mot(mot, e, n):
    return [chiffrer(m, e, n) for m in mot_vers_nombres(mot)]


def dechiffrer_mot(nombres, d, n):
    return nombres_vers_mot([dechiffrer(c, d, n) for c in nombres])


# --- Casser RSA : on factorise n par essais de diviseurs ---
def casser_rsa(n, e):
    """Retourne (p, q, phi, d) a partir de la cle publique (n, e)."""
    p = 2
    while n % p != 0:
        p += 1
    q = n // p
    phi = (p - 1) * (q - 1)
    return p, q, phi, trouver_d(e, phi)
