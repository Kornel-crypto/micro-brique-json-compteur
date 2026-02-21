# bon je fais un nlouveau script et je vais mettre à chaque fonction une doc string comme l'esxrcice demande rick

from typing import Optional, Any
from pathlib import Path
import json

def load_json(path: Path) -> Optional[Any]:
    """
    Promesse: donne un objet json sinon None
    
        - Refus None:
        - si le path n'est pas de type(Path)
        - si le fichier est corrompu ou introuvable
        """
    if not isinstance(path, Path):
        return None
    
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    
def is_dict(data: Any) -> bool:
    """
    Promesse: True si c'est un dict sinon False
    """
    return isinstance(data, dict)

def is_valid_key_value(data: dict) -> bool:
    """
    Promesse: True si la clef "montant" existe et si la value est un int strict sinon False
    
        - Refus False:
            - si la clef n'existe pas
            - si la valeur n'est pas un int

        - Prerequis :
            - le param (data) est un dict
        """
    value = data.get('montant')

    if value is None:
        return False
    
    if type(value) is not int:
        return False
    
    return True

def add_increment_to_dict(data: dict) -> dict:
    """
    Promesse: donne un nouveau dict mis à jour avec un +1 à la valeur (montant)
    
        - Prérequis:
        - le param (data) est un dict contenant la key (montant) est ça valeur est de type int
        """  
    new_dict = dict(data)
    new_dict['montant'] += 1

    return new_dict

def save_new_dict(path: Path, value: dict) -> bool:
    """
    Promesse: True si la value est correct et si la sauvegarde à fonctionné sinon False
    
        - refus False:
            - si le fichier n'arrive pas à sauvegarder ou bien si le chemin est introuvable
            - si le path n'est pas du type Path

        - prérequis:
        - la value doit etre un dict
        """
    if not isinstance(path, Path):
        return False

    try:
        Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
        return True
    except OSError:
        return False
    
def main_add_to_dict(path: Path) -> Optional[tuple[dict, dict, bool]]:
    """
    Orchestration:
    - charge un fichier json
    - verifie si le json est dine un dict avec une key valid et une value strictement int
    - ajoute un +1 à la clef "montant"
    - sauvegarde le nouveau dict dans le fichier d'origine

        - refus None ou False:
        - False si la sauvegarde à échouer
        - None si la path et le dict ne sont pas valide
    """
    current_data = load_json(path)

    if current_data is None:
        return None
    
    if not is_dict(current_data) or not is_valid_key_value(current_data):
        return None
    
    new_data = add_increment_to_dict(current_data)

    saved = save_new_dict(path, new_data)

    return (current_data, new_data, saved)

if __name__ == "__main__":
    path = Path("/Users/novajkaykornel/Desktop/Formation/Chill_du_soir/fevrier2026/21fev/increment.json")

    result = main_add_to_dict(path)

    if result is None:
        print("Probleme avec le chargement du json ou mauvais format du dict attendu")
    else:
        old, new, ok = result
        if not ok:
            print("Probleme avec la sauvegarde")
        else:
            print("Sauvegarde reussi")
            print("Ancienne valeur du dict -> ")
            print(f"{old}")
            print("Nouvelle valeur du dict -> ")
            print(f"{new}")

# j'ai mis un peu de temps mais parce que je voulai sfaire propre ce qui est marrant c'est pas les refus ni la logique metier qui me prend le plus de temps mais l'enrobage le doc string reflechir au nom est au signature, je trouve ceal riogolo car c"'est pas le coeur du programme qui me prend le plus de tmeps mais la chaair autour ^^

# ha j evois qu'en fait eje peut faire d'un coup les deux exercice car j'ai fait les docstring et aussi je peut repondre aux questions du plat pricipal avec ce script

# Où est la précondition ?

# je suis pas sure de super comprendre ce que tu dis je dirais ligne 96 car à partir de la on sure de la data

# Où est le refus technique ?

# au load_data car on refuse si la path n'est pas un path ou si le fichier à un probleme

# Où est la logique métier ?

# la logique metier et c'esrt rigolo je trouve ^^, de la ligne 57 a 60 ce tous simple tout le reste et juste un tuyau pour arriver à cela alors j eme suis dit une chose en vrai c'est super important de faire des focniton modulaire car juste pour faire un simple +1 sur unne clef motant quand je voix la taille du code j eme dis que oui en effet c'esst mieux de rendre les fonction le plus modulaire possible, par exemple verifie 'montant' et que ce soit un int ok on pourrais penser à en faire une qui prend en param la clef et en param le type de la valeur à verifier, je donne un exemple pour explique mon point donc ou ij 'ia fait ce pipeline sur lui meme car l'exo ne demande pas de le prevoir dans un reseeaux de pipeline ... boumm tiens je viens d'avoir une revelation ave ce mot rick je te jure que c'est vrai reseaux de pipeline mdr je suis trop content je t'explique pas mais je pense que tu as compris pourquoi ce mot ma tilter de ouf dans mon esprit lol

# Où est la sortie propre ?

# ligne 103 dans le tuple du return de la fonction d'orchestration tous est la, on sait les vaaleur in out si la save à focntionner le seul truc qui reste c'est de gere si cette focntion renvoie None donc un erreur avant le happy path final

# bon voilà j'ai pris un peu mon temps mais je pense avoir repondu aux deux exo rick ^^
