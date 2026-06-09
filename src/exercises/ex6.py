import pandas as pd
import matplotlib.pyplot as plt


def fun_total_goals(data) -> tuple[int, int, int]:
    """
    Devuelve una tupla con el número de goles totales del equipo local, contra y total
    Args:
        Dataframe
    Return:
        tuple(int, int, int)
            -Número total de goles de los equipo como locales
            -Número total de goles de los equipo como visitantes
            -Número total de goles
    """

    home = int(sum(data['FTHG']))
    away = int(sum(data['FTAG']))
    total = home + away

    return (home, away, total)

def fun_total_goals_by_team(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Calcula el numero total de goles de cada equipo
    Args:
        Dataframe
    Returns:
         Tuple(DataFrame, DataFrame, Dataframe)
            -Número de goles como local de cada equipo
            -Número de goles como visitante de cada equipo
            -Número total de goles de cada equipo
    """

    local = data.groupby('HomeTeam')['FTHG'].sum()
    local = local.sort_values(ascending=False)
    visitante = data.groupby('AwayTeam')['FTAG'].sum()
    visitante = visitante.sort_values(ascending=False)

    total = local.add(visitante, fill_value=0).astype(int)
    total = total.sort_values(ascending=False)

    columns = ['Equipo', 'Goles']

    df_local = local.reset_index()
    df_local.columns = columns
    df_local = df_local.reset_index(drop=True)

    df_visitante = visitante.reset_index()
    df_visitante.columns = columns
    df_visitante = df_visitante.reset_index(drop=True)

    df_total = total.reset_index()
    df_total.columns = columns
    df_total = df_total.reset_index(drop=True)

    return df_local, df_visitante, df_total

def fun_summary_1996_2025(
                            total_points_by_team,
                            home_goals_by_team,
                            away_goals_by_team,
                            total_goals_by_team
                        ) -> pd.DataFrame:
    """
    Concatena los 4 dataframes para crear uno de resumen
    Args:
        4 Dataframes:
            -Dataframe con los puntos totales de cada equipo
            -Dataframe con los goles totales de cada equipo como locales
            -Dataframe con los goles totales de cada equipo como visitantes
            -Dataframe con los goles totales de cada equipo
    Returns:
        Dataframe:
            Resumen con los datos de todos los datos de cada equipo
                columnas:
                    -Equipo
                    -Puntos
                    -Goles_Local
                    -Goles_Visitante
                    -Goles_Totales

    """
    summary = pd.merge(total_points_by_team, home_goals_by_team, on='Equipo', how='outer')

    summary = pd.merge(summary, away_goals_by_team, on='Equipo', how='outer')

    summary = pd.merge(summary, total_goals_by_team, on='Equipo', how='outer')

    summary.columns = ['Equipo', 'Puntos', 'Goles_Local', 'Goles_Visitante', 'Goles_Totales']

    summary = summary.sort_values(by='Puntos', ascending=False).reset_index(drop=True)

    return summary

def podium(summary: pd.DataFrame)-> None:
    """
    Crea una gráfica con los equipos de podium y la guarda en el equipo
    Args:
        Dataframe(summary_1996_2025)
    Returns:
        None
    """
    import config

    top = summary.head(3).copy()

    podio = top['Equipo'].to_list()

    podio = [podio[1], podio[0], podio[2]]

    alturas = [8, 10, 6]

    colores = ['#C0C0C0', '#FFD700', '#CD7F32']

    plt.figure(figsize = (10,10))

    barras = plt.bar(podio, alturas, color = colores)

    for i, barra in enumerate(barras):
        altura = barra.get_height()
        centro = barra.get_x() + barra.get_width() / 2.0

        plt.text(centro, altura + 0.3, podio[i],
                 ha='center', va='bottom', fontsize=12, fontweight='bold', color='black')

    plt.title('Podio Histórico de La Liga', fontsize = 14, fontweight='bold')

    plt.xticks([])
    plt.yticks([])

    ax = plt.gca()
    for borde in ['top', 'bottom', 'left', 'right']:
        ax.spines[borde].set_visible(False)

    plt.ylim(0, 12)
    plt.tight_layout()


    plt.savefig(f"img/grafica_ex6_{config.nom_alumne}_{config.date_time}.png")
    plt.close()
