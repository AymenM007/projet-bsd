import rsa_jouet as r
import sha_tools as s

assert r.fabriquer_cles(5, 11, 3) == (55, 40, 27)
assert r.chiffrer(9, 3, 55) == 14 and r.dechiffrer(14, 27, 55) == 9
assert r.chiffrer_mot("BSD", 3, 55) == [1, 2, 27]
n, phi, d = r.fabriquer_cles(61, 53, 17)
assert (n, d) == (3233, 2753)
assert r.chiffrer(65, 17, 3233) == 2790
assert s.hash_texte("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
assert s.hash_texte("") == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
assert s.hash_texte("BSD") == "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"
print("Tous les tests passent.")
