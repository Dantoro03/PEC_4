import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / 'src'))

import unittest
import os
import pandas as pd
from exercises import ex6


class TestEx6(unittest.TestCase):

    def setUp(self):
        """
        Creamos un dataframe de prueba del que conoceremos previamente los resultados

        """

        self.df_test = pd.DataFrame({
            'HomeTeam': ['Real Madrid', 'Barcelona', 'Valencia'],
            'AwayTeam': ['Barcelona', 'Valencia', 'Real Madrid'],
            'FTHG': [1, 2, 4],  # Goles locales
            'FTAG': [3, 0, 0]  # Goles visitantes
        })

    def test_fun_total_goals(self):
        """
        Comprueba que la suma de goles es la correcta
        """

        goles_locales, goles_visitante, goles_totales = ex6.fun_total_goals(self.df_test)

        self.assertEqual(goles_locales, 7)
        self.assertEqual(goles_visitante, 3)
        self.assertEqual(goles_totales, 10)

    def test_fun_total_goals_by_team(self):
        """
        Comprueba la repartición de goles por equipo y la estructura de los datos
        """
        df_l, df_v, df_t = ex6.fun_total_goals_by_team(self.df_test)

        self.assertListEqual(list(df_l.columns),['Equipo','Goles'])

        goles_barcelona = df_t.loc[df_t['Equipo'] == 'Barcelona', 'Goles'].values[0]
        self.assertEqual(goles_barcelona, 5)

        self.assertEqual(df_t.iloc[0]['Equipo'], 'Barcelona')
        self.assertEqual(df_t.iloc[-1]['Equipo'], 'Real Madrid')

    def test_fun_summary_1996_2025(self):
        """
        Comprueba que la concatenación de dataframes sea correcta
        """
        df_puntos = pd.DataFrame({'Equipo': ['Barcelona','Real Madrid', 'Valencia'], 'Puntos': [100, 90, 50]})
        df_g_local = pd.DataFrame({'Equipo': ['Barcelona','Real Madrid', 'Valencia'], 'Goles': [3, 2, 1]})
        df_g_vis = pd.DataFrame({'Equipo': ['Barcelona','Real Madrid', 'Valencia'], 'Goles': [4, 0, 1]})
        df_g_tot = pd.DataFrame({'Equipo': ['Barcelona','Real Madrid', 'Valencia'], 'Goles': [7, 2, 2]})

        summary = ex6.fun_summary_1996_2025(df_puntos, df_g_local, df_g_vis, df_g_tot)

        esperadas = ['Equipo', 'Puntos' ,'Goles_Local', 'Goles_Visitante', 'Goles_Totales']
        self.assertListEqual(list(summary.columns), esperadas)

        self.assertEqual(summary.iloc[0]['Equipo'], 'Barcelona')

    def test_podium_generates_image(self):
        """
        Comprueba que la función guarde la imagen en el lugar correcto
        """

        #Guardamos el directorio original de este archivo
        directorio_original = os.getcwd()

        #Buscamos el directorio src y nos localizamos ahi para poder ejecutar el test
        raiz = Path(__file__).resolve().parents[1]
        carpeta_src = raiz / 'src'

        os.chdir(carpeta_src)

        try:
            df_podium_test = pd.DataFrame({
                'Equipo': ['Barcelona', 'Real Madrid', 'Atlético', 'Valencia'],
                'Puntos': [100, 85, 70, 50],
                'Goles_Local': [50, 40, 30, 20],
                'Goles_Visitante': [35, 30, 25, 15],
                'Goles_Totales': [85, 70, 55, 35]
            })

            ex6.podium(df_podium_test)

            import config

            ruta = carpeta_src /'img'/f"grafica_ex6_{config.nom_alumne}_{config.date_time}.png"
            archivo = os.path.exists(str(ruta))
            self.assertTrue(archivo, f"El gráfico no se encuentra en la ruta esperada: {ruta}")

            if archivo:
                os.remove(str(ruta))

        #Por ultimo volvemos a localizarnos en el directorio actual
        finally:
            os.chdir(directorio_original)
if __name__ == '__main__':
    unittest.main()