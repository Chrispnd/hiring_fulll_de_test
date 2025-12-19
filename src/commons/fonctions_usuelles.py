import fnmatch
import os

def get_file_in_repository(repository : str, match_string : str = "*", extension : str = "csv") -> list:
    """
    Récupère la liste des fichiers ayant un nom similaire à la chapine 'match_string' passée dans un répertoire donné

    Args:
        repository (str) : Répertoire dans lequel récupérer les fichiers
        match_string (str) : Chaîne de caractère à récupérer dans le nom des fichiers
        extension (str) : Extension des fichiers (.csv, .xlsx etc...)

    Return:
        liste des fichiers présents
    """
    liste_fichiers = []
    for racine, repertoires, fichiers in os.walk(repository):
        for fichier in fichiers:
            if fnmatch.fnmatch(fichier, '*' + str(match_string) + '*.' + str(extension)):
                chemin_complet = os.path.join(racine, fichier)
                liste_fichiers.append(chemin_complet)

    return liste_fichiers