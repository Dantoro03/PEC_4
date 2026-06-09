import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def graf(data: pd.DataFrame, selected_teams:list)-> None:
    """
    Creamos un grafo que muestre los partidos que han jugado entre sí los equipos seleccionados
    Args:
        Dataframe con los datos de todos los equipos
        Lista de equipos seleccionados
    """
    import config

    local = data['HomeTeam'].isin(selected_teams)

    visitante = data['AwayTeam'].isin(selected_teams)

    df_filtrado = data[local & visitante]

    # Al ordenar los nombres alfabéticamente dentro del groupby,
    # fusionamos los partidos de ida y vuelta en la misma dirección
    df_filtrado['Equipo_A'] = df_filtrado[['HomeTeam', 'AwayTeam']].min(axis=1)
    df_filtrado['Equipo_B'] = df_filtrado[['HomeTeam', 'AwayTeam']].max(axis=1)

    # Ahora agrupamos por esta pareja única
    g_weight = df_filtrado.groupby(['Equipo_A', 'Equipo_B']).size().reset_index(name='Num_partidos')

    # Creamos el grafo usando estas nuevas columnas unificadas
    g = nx.from_pandas_edgelist(g_weight,
                                source='Equipo_A',
                                target='Equipo_B',
                                edge_attr='Num_partidos'
                            )

    pos = nx.spring_layout(g, k=0.5, seed=123)

    plt.figure(figsize = (10,10))

    nx.draw(g, pos, with_labels=True, node_color='Blue', node_size=500, font_size=10)

    etiquetas = nx.get_edge_attributes(g, 'Num_partidos')

    nx.draw_networkx_edge_labels(g, pos, edge_labels=etiquetas, font_size=10)

    plt.savefig(f"img/grafica_ex7_{config.nom_alumne}_{config.date_time}.png")
    plt.close()
