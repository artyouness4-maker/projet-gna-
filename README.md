# Projet RNG – Générateurs de Nombres Aléatoires

Projet académique portant sur l’implémentation, l’analyse statistique et l’étude de sécurité
de différents générateurs de nombres aléatoires (PRNG et CSPRNG).

Ce projet illustre :
- la différence entre générateurs statistiques et cryptographiques
- les limites des tests statistiques
- les vulnérabilités liées à une mauvaise utilisation (seed / nonce)
- des attaques concrètes sur certains RNG

--

PROJECT/
│
├── ATTACKS/              # Attaques pédagogiques
│   ├── attack_lcg.py
│   ├── attack_keystream.py
│   ├── attack_mt_clone.py
│   ├── bonus_aes_ctr.py
│   ├── common.py
│   └── __init__.py
│
├── GENERATORS/           # Implémentations des RNG
│   ├── LCG.py
│   ├── MT.py
│   ├── BBS.py
│   ├── GAUSS_BoxMuller.py
│   ├── hmac.py
│   ├── os_random.py
│   ├── XOR.py
│   └── __init__.py
│
├── TESTS/                # Tests statistiques
│   └── ...
│
├── GRAPHICS/             # Génération des graphes
│   └── Graphe.py
│            
│
├── run_tests.py
├── run_attacks.py
├── run_plots.py
├── requirements.txt
└── README.md

---

#  Générateurs implémentés

## Générateurs non cryptographiques

### • LCG (Linear Congruential Generator)
Générateur simple basé sur une récurrence linéaire modulo 2^32.

### • MT19937 (Mersenne Twister)
Très bon générateur statistique.
 Non sécurisé cryptographiquement.

### • Box–Muller
Transformation produisant une distribution gaussienne à partir d’un PRNG uniforme.

---

## Générateurs cryptographiques

### • Blum Blum Shub (BBS)
Sécurité basée sur la factorisation.
Version pédagogique (p, q petits).

### • HMAC-DRBG (SP800-90A)
Implémentation standard basée sur SHA-256.

### • OS Random (os.urandom)
CSPRNG du système d’exploitation.

### • XOR-NRBG
Combinaison hybride de deux flux par XOR.

---

#  Tests statistiques implémentés

Les générateurs sont évalués via :

- Histogramme des fréquences (0–255)
- Entropie de Shannon
- Min-entropie
- Test χ² (uniformité)
- Test KS (Kolmogorov-Smirnov)
- Autocorrélation (lags multiples)
- Tests sur les bits (balance, runs)
- Ratio de compression

Les résultats sont sauvegardés dans :




# Attaques implémentées

## 1. Bruteforce du seed LCG
Récupération du seed à partir d’un petit nombre de sorties observées.

## 2. Réutilisation de keystream
Si le même nonce est utilisé :

c1 XOR c2 = m1 XOR m2

Démonstration pédagogique de vulnérabilité type stream cipher.

##  3. Clonage MT19937
Reconstruction complète de l’état interne à partir de 624 sorties 32-bit.

## Bonus – AES-CTR
Démonstration réelle de la vulnérabilité en cas de réutilisation du nonce.

---









## Génération des graphes



---

#
---

#  Objectifs pédagogiques

Ce projet permet de comprendre :

- La différence entre qualité statistique et sécurité cryptographique
- Pourquoi MT19937 n’est pas sécurisé malgré d’excellentes statistiques
- L’importance du seed et du nonce
- Les risques liés à une mauvaise utilisation d’un CSPRNG
- Comment cloner un PRNG linéaire

---



# Conclusion

Ce projet met en évidence que :

Un générateur peut réussir les tests statistiques  
Sans pour autant être sécurisé cryptographiquement  

La sécurité dépend :
- de la structure interne
- de la taille d’état
- de l’imprévisibilité
- et de la bonne utilisation (nonce/seed)

---

# Auteur ; younes 


