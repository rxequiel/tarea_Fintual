# Clase que representa una acción (Stock)
class Stock:
    def __init__(self, nombre, cantidad, precio):
        """
        Inicializa un objeto Stock.
        
        :param nombre: Nombre de la acción (string)
        :param cantidad: Cantidad de acciones en el portafolio (int o float)
        :param precio: Precio actual de la acción (float)
        """
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def current_price(self):
        """
        Devuelve el precio actual de la acción.
        """
        return self.precio


# Clase que representa un portafolio de acciones
class Portfolio:
    def __init__(self, stocks, allocation):
        """
        Inicializa un objeto Portfolio.
        
        :param stocks: Lista de objetos Stock que forman el portafolio
        :param allocation: Diccionario con la distribución objetivo {nombre_stock: porcentaje_objetivo en decimales}
        """
        self.stocks = stocks
        self.allocation = allocation

    def rebalance(self):
        """
        Indica qué acciones deben comprarse o venderse
        para alcanzar la distribución objetivo del portafolio.
        """
        # Calcular el valor total del portafolio
        total_value = sum(stock.cantidad * stock.current_price() for stock in self.stocks)

        # Calcular el valor actual de cada stock como fracción del total
        current_distribution = {}
        for stock in self.stocks:
            current_distribution[stock.nombre] = (stock.cantidad * stock.current_price()) / total_value

        # Comparar con la distribución objetivo y determinar compras/ventas
        actions = {}
        for stock_name, target_frac in self.allocation.items():
            current_frac = current_distribution.get(stock_name, 0)
            difference = target_frac - current_frac
            if difference > 0:
                actions[stock_name] = f"Comprar {difference:.2f} del portafolio"
            elif difference < 0:
                actions[stock_name] = f"Vender {abs(difference):.2f} del portafolio"
            else:
                actions[stock_name] = "No hacer nada"

        return actions


# -------------------
# Ejemplo de uso
# -------------------
if __name__ == "__main__":
    # Crear stocks
    stock1 = Stock("META", 50, 300)
    stock2 = Stock("AAPL", 30, 150)

    # Distribución objetivo en decimales: 0.4 META, 0.6 AAPL
    allocation = {"META": 0.4, "AAPL": 0.6}

    # Crear portafolio
    portfolio = Portfolio([stock1, stock2], allocation)

    # Ejecutar rebalance
    rebalance_actions = portfolio.rebalance()
    for stock, action in rebalance_actions.items():
        print(f"{stock}: {action}")
