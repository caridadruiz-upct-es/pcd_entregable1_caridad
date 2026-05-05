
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
    

class Almacen:
    """Almacén que contiene un catálogo de repuestos"""
    
    def __init__(self, nombre: str, localizacion: str):
        self.nombre = nombre
        self.localizacion = localizacion
        self.__catalogo = []   # lista privada de objetos Repuesto

    def añadir_repuesto(self, repuesto: Repuesto):
        """Añade un repuesto al catálogo."""
        self.__catalogo.append(repuesto)

    def buscar_repuesto(self, nombre: str):
        """Busca un repuesto por nombre"""
        for r in self.__catalogo:
            if r.nombre == nombre:
                return r
        return None

    def listar_repuestos(self):
        """Devuelve una cadena con todos los repuestos."""
        if not self.__catalogo:
            return 
        return "\n".join(str(r) for r in self.__catalogo)
