import pandas as pd
import matplotlib.pyplot as plt

def total_matches(data: pd.DataFrame)-> pd.DataFrame:
    """
    Recibe el dataframe y crea otro con el numero total de partidos de cada equipo

    Args:
        Dataframe con todos los datos
    Returns:
        Dataframe con el total de partidos
    """
    #Creamos dos series con el numero de partidos de local y visitante de cada equipo
    local = data["HomeTeam"].value_counts()
    visitante = data["AwayTeam"].value_counts()

    #Unimos las dos series para tener el numero de partidos totales
    total = local.add(visitante, fill_value=0).astype(int)

    #Creamos un dataframe con el total de partidos jugados de cada equipo
    matches_team_total = total.reset_index()
    matches_team_total.columns = ['Equipo', 'Partidos']

    return matches_team_total

def plot_matches_team_total(data: pd.DataFrame) -> None:
    """
    Recibe un dataframe y crea un gráfico de barras.
    Args:
        Dataframe con los datos del total de partidos  jugados
    """
    import config

    #Ordenamos el dataframe
    data_ord = data.sort_values(by="Partidos", ascending=False)

    plt.figure(figsize=(10, 10))

    plt.bar(data_ord["Equipo"], data_ord["Partidos"], color = 'Green', alpha = 0.8)

    plt.title("Número de partidos en Liga", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Equipo", fontsize=12)
    plt.ylabel("Partidos", fontsize=12)
    plt.xticks(rotation=45, ha='right', fontsize=10)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.tight_layout()

    plt.savefig(f"img/grafica_ex2_{config.nom_alumne}_{config.date_time}.png")
    plt.close()
