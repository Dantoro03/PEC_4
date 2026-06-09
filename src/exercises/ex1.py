import pandas as pd
import matplotlib.pyplot as plt

def load_and_eda(file: str ) -> pd.DataFrame:
    """
    Carga un dataframe y hace una primera limpieza eliminando columnas especificadas

    Args:
        file: ruta del archivo CSV
    Returns:
        pd.DataFrame: dataframe limpio con las columnas eliminadas
    """
    df = pd.read_csv(file)
    del_cols: list[str] = ["HTHG", "HTAG", "HTR"]
    df = df.drop(columns=del_cols)
    return df

def plot_home_away_goals(data) -> None:
    """
    Crea dos graficos de caja que muestran la distribución de los goles del equipo local
    y del visitante y los guarda en la carpeta img

    Args:
        data: dataframe de pandas con los datos de La Liga de las temporadas
        entre 1995 y 2025
    """
    #importamos el archivo config dentro de la función para que se llame desde la carpeta src
    import config

    plot_col = ["FTHG", "FTAG"]

    plt.figure(figsize=(10, 10))

    data.boxplot(column=plot_col)

    plt.title("Distribución de los goles de La Liga (1995-2025)", fontsize=14, fontweight='bold')
    plt.ylabel("Goles por partido", fontsize=12)
    plt.xticks([1,2], ["Goles Local", "Goles Visitante"], fontsize=12)

    plt.savefig(f"img/grafica_ex1_{config.nom_alumne}_{config.date_time}.png")
    plt.close()
