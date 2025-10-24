Portfolio Rebalance Python

Descripción:
    Este proyecto implementa un modelo simple de portafolio de acciones usando programación orientada a objetos en Python.
    Permite:
        - Representar acciones individuales (Stock) con cantidad y precio actual.
        - Crear un portafolio (Portfolio) que contenga varias acciones.
        - Calcular qué acciones se deben comprar o vender para alcanzar una distribución objetivo del portafolio usando el método rebalance().

--Estructura de Clases:
    --Stock
        Atributos: nombre, cantidad, precio
        Método: current_price() → devuelve el precio actual de la acción

    --Portfolio:
        Atributos: lista de objetos Stock, diccionario allocation con distribución objetivo (en decimales)
        Método: rebalance() → devuelve un diccionario indicando, para cada acción, si se debe comprar, vender o no hacer nada

--Ejemplo de uso

        from portafolio import Stock, Portfolio

                # Crear acciones
                stock1 = Stock("META", 50, 300)
                stock2 = Stock("AAPL", 30, 150)

                # Distribución objetivo (en decimales)
                allocation = {"META": 0.4, "AAPL": 0.6}

                # Crear portafolio
                portfolio = Portfolio([stock1, stock2], allocation)

                # Ejecutar rebalance
                rebalance_actions = portfolio.rebalance()
                for stock, action in rebalance_actions.items():
                    print(f"{stock}: {action}")

--Salida esperada:
    META: Vender 0.37 del portafolio
    AAPL: Comprar 0.37 del portafolio

--Requisitos
    Python 3.x

--Cómo ejecutar
  1. Clonar el repositorio
  2. Ejecutar el script principal: python portafolio.py

--Notas
  - La distribución objetivo se define en decimales (por ejemplo, 0.4 para 40%).
  - Este proyecto es una implementación simplificada para fines educativos y de demostración.