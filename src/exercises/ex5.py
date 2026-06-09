import pandas as pd
import numpy as np

def add_points(data) -> pd.DataFrame:
    """
    Añade dos columnas al Dataframe con los puntos ganados por el equipo local y visitante
    Args:
        Dataframe
    Returns:
        Dataframe
    """

    resultados = [
        data['FTR'] == 'H',
        data['FTR'] == 'A',
        data['FTR'] == 'D',
    ]

    puntos_home = [3, 0 ,1]

    puntos_away = [0, 3 ,1]

    data['points_home'] = np.select(resultados, puntos_home)
    data['points_away'] = np.select(resultados, puntos_away)

    return data

def fun_total_points(data: pd.DataFrame) -> tuple[pd.Series, pd.DataFrame]:
    """
    Crea un dataframe que con el numero de puntos ganados por cada equipo en todas las temporadas
    Args:
        Dataframe
    Returns:
         tuple(Series, Dataframe)
            -Series (indice= Equipo, valores = Puntos
            -Dataframe (Columnas: Equipo, Puntos)
    """
    local = data.groupby('HomeTeam')['points_home'].sum()
    visitante = data.groupby('AwayTeam')['points_away'].sum()

    total = local.add(visitante, fill_value=0).astype(int)
    total = total.sort_values(ascending=False)

    df_total = total.reset_index()
    df_total.columns = ['Equipo', 'Puntos']
    df_total = df_total.reset_index(drop=True)


    return total, df_total

def alltime_winner(df_total_points: pd.DataFrame) -> str:
    """
    Devuelve al equipo con más puntos acumulados
    Args:
        Dataframe
    Returns:
        string
    """

    ganador = df_total_points.iloc[0,0]
    return str(ganador)
