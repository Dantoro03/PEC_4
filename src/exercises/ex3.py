import pandas as pd
import matplotlib.pyplot as plt

def goals_distribution(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Crea dos dataframes en los que el indice es el numero de goles marcados y la columna
    los partidos que se han marcado esa cantidad de goles.
    Args:
        Dataframe
    Return:
        Tupla de dos dataframe
    """
    distr_home = data['FTHG'].value_counts()
    distr_away = data['FTAG'].value_counts()

    distr_goals_home = distr_home.reset_index()
    distr_goals_away = distr_away.reset_index()

    distr_goals_home.columns = ['Goles', 'Partidos']
    distr_goals_away.columns = ['Goles', 'Partidos']

    df_distr_home = distr_goals_home.sort_values(by="Goles").reset_index(drop=True)
    df_distr_away = distr_goals_away.sort_values(by="Goles").reset_index(drop=True)

    return df_distr_home, df_distr_away

def plot_goals_distribution(df_h: pd.DataFrame, df_a: pd.DataFrame) -> None:
    """
    Crea una imagen con dos graficos que muestre la distribución de goles
    del equipo local y visitante
    Args:
        Dos dataframes
    """
    import config
    plt.figure(figsize=(10, 10))

    plt.plot(df_h['Goles'], df_h['Partidos'],
             label='Goles Local', marker='o', linewidth=2, color='green')
    plt.plot(df_a['Goles'], df_a['Partidos'],
             label='Goles Visitante' ,marker='o', linewidth=2, color='green')
    plt.title("Distribución de goles por partido", fontsize=14, fontweight='bold')
    plt.xlabel("Goles por partido", fontsize=12)
    plt.ylabel("Partidos", fontsize=12)

    plt.xticks(df_h["Goles"], ha='right', fontsize=10)

    plt.legend(fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.5)

    plt.savefig(f"img/grafica_ex3_{config.nom_alumne}_{config.date_time}.png")
    plt.close()
