
class Repuesto:
    """Representa una pieza de repuesto en un almacén"""
    
    def __init__(self, nombre: str, proveedor: str, cantidad: int, precio: float):
        self.nombre = nombre
        self.proveedor = proveedor
        self.__cantidad = cantidad   #atributo privado
        self.precio = precio

    def get_cantidad(self) -> int:
        """cantidad disponible privada"""
        return self.__cantidad

    def reducir_stock(self, unidades: int):
        """Reduce el stock en 'unidades'"""
        if unidades <= 0:
            raise ValueError("El número de unidades a reducir debe ser positivo")
        if unidades > self.__cantidad:
            raise ValueError("Stock insuficiente")
        self.__cantidad -= unidades

    def __str__(self):
        return f"{self.nombre} (Proveedor: {self.proveedor}) - {self.__cantidad} uds. - {self.precio}€"
    

