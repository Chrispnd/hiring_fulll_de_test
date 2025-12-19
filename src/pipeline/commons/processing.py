import numpy as np
import pandas as pd

def check_tax_value(df: pd.DataFrame, tax_rate: int = 20):
    """Permet de vérifier que la taxe a bien été calculée dans les données transmises et de s'assurer que nous intégrons des données fiables.
    
    Args:
        df (pd.DataFrame) : Dataframe des données
        tax_rate (int) : Taux de TVA
        
    Return:
        df (pd.DataFrame) : Dataframe initial sans les lignes avec un calcul de TVA KO
        df_ko_tax (pd.DataFrame) : Dataframe contenant les lignes pour lesquelles une erreur de calcul est remontée, permettant ainsi un traitement ultérieur de ces lignes 
        selon le besoin.
    """

    df["calculated_tax"] = (df["amount_excl_tax"] * (1 + tax_rate / 100)).round(2)
    df["check_tva"] = np.where(df["calculated_tax"] == df["amount_inc_tax"], "ok", "ko")

    df_ko_tax = df[df["check_tva"] == 'ko']

    df = df[df["check_tva"] != 'ko']

    df = df.drop(["calculated_tax", "check_tva"], axis = 1)

    return df, df_ko_tax