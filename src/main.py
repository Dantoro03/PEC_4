import os
import argparse
import config
from exercises import ex1, ex2, ex3, ex4, ex5, ex6, ex7

def entorno():
    """
    Crea la carpeta img si no existe
    """
    #Buscamos la carpeta en config y si no existe la creamos
    if not os.path.exists(config.IMG_DIR):
        os.makedirs(config.IMG_DIR)

entorno()

def main():
    """
    Creamos el script para configurar el archivo main y poder ejecutar -h/--help y -ex
    """
    parser = argparse.ArgumentParser(
        description="Script para ejecutar todas las funciones"
    )
    parser.add_argument(
        '-ex','--exercise',
        type=int,
        nargs='?',
        default=7,
        const=7,
        dest='ex',
        help="Ejecuta las funciones hasta el numero indicado"
    )

    args = parser.parse_args()
    num_ex = args.ex

    print(f'Ejecutando los ejercicios en cascada hasta {num_ex}')

    if num_ex >= 1:
        print("\n[Ejecutando Ejercicio 1...]")
        df = ex1.load_and_eda(config.FILE_PATH)
        ex1.plot_home_away_goals(df)

    if num_ex >= 2:
        print("\n[Ejecutando Ejercicio 2...]")
        df_partidos_totales = ex2.total_matches(df)

        # Imprimimos los diez primeros equipos
        print(df_partidos_totales.head(10))
        # Guardamos el numero de partidos más alto
        maximo_partido = df_partidos_totales["Partidos"].max()
        # Imprimimos los equipos que han jugado el maximo número de partidos
        print(df_partidos_totales[df_partidos_totales['Partidos'] == maximo_partido])

        ex2.plot_matches_team_total(df_partidos_totales)

    if num_ex >= 3:
        print("\n[Ejecutando Ejercicio 3...]")

        distr_goals_home, distr_goals_away = ex3.goals_distribution(df)
        ex3.plot_goals_distribution(distr_goals_home, distr_goals_away)

    if num_ex >= 4:
        print("\n[Ejecutando Ejercicio 4...]")
        res = ex4.ftr(df)
        print(res)
        print(f'El equipo local ha ganado un {res.iloc[0, 2]}%')
        ex4.plot_ftr(res)

    if num_ex >= 5:
        print("\n[Ejecutando Ejercicio 5...]")
        df = ex5.add_points(df)
        print(df.head(10))
        serie_puntos_total, df_puntos_total = ex5.fun_total_points(df)
        print(serie_puntos_total.head(10))
        print(df_puntos_total.head(10))
        ganador = ex5.alltime_winner(df_puntos_total)

        print(f'El ganador historico de La Liga es el {ganador}')

    if num_ex >= 6:
        print("\n[Ejecutando Ejercicio 6...]")
        goles = ex6.fun_total_goals(df)
        print(goles)
        home_goals_by_team, away_goals_by_team, total_goals_by_team \
            = ex6.fun_total_goals_by_team(df)
        print(total_goals_by_team.head(10))
        summary_1996_2025 = ex6.fun_summary_1996_2025(df_puntos_total,
                                                      home_goals_by_team,
                                                      away_goals_by_team,
                                                      total_goals_by_team
                                                      )
        print(summary_1996_2025.head(10))
        ex6.podium(summary_1996_2025)

    if num_ex >= 7:
        print("\n[Ejecutando Ejercicio 7...]")
        equipos = ['Barcelona', 'Real Madrid', 'Ath Madrid', 'Valencia', 'Ath Bilbao']
        ex7.graf(df, equipos)

if __name__ == "__main__":
    main()
