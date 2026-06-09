import pandas as pd
import matplotlib.pyplot as plt

def ftr(data) -> pd.DataFrame:
    """
    Devuelve un dataframe con el número de partidos ganados por los locales,
    ganados por los visitantes y empatados.
    Args:
        Dataframe
    Return:
        DataFrame
    """
    results = data['FTR'].value_counts()

    df_results = results.reset_index()
    df_results.columns = ['Equipo', 'Partidos Ganados']

    total = df_results['Partidos Ganados'].sum()
    df_results['Porcentaje'] = round(((df_results['Partidos Ganados'] / total) * 100), 2)

    return df_results

def plot_ftr(ftr: pd.DataFrame) -> None:
    """
    Crea un grafico con los partidos ganados por el equipo local, por el visitante o los empatados
    Args:
        Dataframe
    """
    import config

    plt.figure(figsize=(10, 10))

    plt.bar(ftr['Equipo'], ftr['Partidos Ganados'], color='green', alpha=0.5)

    plt.title('Partidos ganados', fontsize=14, fontweight='bold')
    plt.ylabel('Número de partidos', fontsize=12)

    plt.savefig(f"img/grafica_ex4_{config.nom_alumne}_{config.date_time}.png")
    plt.close()
