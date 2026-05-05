
from abc import ABC, abstractmethod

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



class UnidadCombate(ABC):
    """Clase base abstracta para toda unidad militar imperial."""
    
    def __init__(self, identificador_combate: str, clave_transmision: int):
        self._identificador_combate = identificador_combate
        self._clave_transmision = clave_transmision

    @abstractmethod
    def mostrar_info(self) -> str:
        """Método que debe implementar cada subclase."""
        pass

    def get_id_combate(self) -> str:
        """Devuelve el identificador de combate."""
        return self._identificador_combate
    


class VehiculoTerrestre(UnidadCombate):
    """
    Vehículo terrestre imperial (tanques, AT-AT, etc.).
    Hereda de UnidadCombate pero NO es abstracta.
    """
    
    def __init__(self, identificador_combate: str, clave_transmision: int, nombre: str):
        super().__init__(identificador_combate, clave_transmision)
        self.nombre = nombre

    def mostrar_info(self) -> str:
        return f"Vehículo Terrestre '{self.nombre}' ({self._identificador_combate})"
    



class Nave(UnidadCombate, ABC):
    """Clase base abstracta para todo tipo de nave."""
    
    def __init__(self, identificador_combate: str, clave_transmision: int,
                 nombre: str, catalogo_repuestos: List[str]):
        super().__init__(identificador_combate, clave_transmision)
        self.nombre = nombre
        self.catalogo_repuestos = catalogo_repuestos

    @abstractmethod
    def solicitar_repuesto(self, repuesto_nombre: str) -> str:
        """Método para solicitar un repuesto (cada nave lo implementa)."""
        pass