# Micro-brique — JSON compteur (+1)

## But
Charger un JSON contenant une clé `montant` (int), incrémenter `montant` de 1, puis sauvegarder.

## Pipeline
1. Load JSON (refus technique si fichier illisible/corrompu)
2. Précondition métier : dict + clé `montant` + valeur int strict
3. Logique métier : +1 sur `montant`
4. Save JSON
5. Sortie : (ancien dict, nouveau dict, succès sauvegarde)

## Exemple JSON
```json
{ "montant": 5 }