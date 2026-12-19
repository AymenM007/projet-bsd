import classiques as c

CLE_SUB = "QWERTYUIOPASDFGHJKLZXCVBNM"
assert c.cesar_chiffrer("BONJOUR", 3) == "ERQMRXU"
assert c.cesar_dechiffrer("ERQMRXU", 3) == "BONJOUR"
assert (16, "BONJOUR") in c.cesar_force_brute(c.cesar_chiffrer("BONJOUR", 16))
assert c.substitution_chiffrer("ATTAQUE", CLE_SUB) == "QZZQJXT"
assert c.substitution_dechiffrer("QZZQJXT", CLE_SUB) == "ATTAQUE"
assert c.transposition_chiffrer("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD"
assert c.transposition_dechiffrer("ESIEVMRZANOIDUD", "PORTE") == "RENDEZVOUSAMIDI"
print("Tous les tests du TP1 passent.")
