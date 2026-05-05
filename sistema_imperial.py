
from abc import ABC, abstractmethod
from enum import Enum
from typing import List, Optional


class ClaseNaveEnum(Enum):
    """Clase de nave estelar según el Imperio."""
    EJECUTOR = "Ejecutor"
    ECLIPSE = "Eclipse"
    SOBERANO = "Soberano"

class UbicacionEnum(Enum):
    """Ubicaciones posibles para una estación espacial."""
    ENDOR = "Endor"
    CUMULO_RAIMOS = "Cúmulo Raimos"
    NEBULOSA_KALIIDA = "Nebulosa Kaliida"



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


class EstacionEspacial(Nave):
    """Estación espacial con tripulación, pasaje y ubicación."""
    
    def __init__(self, identificador_combate: str, clave_transmision: int,
                 nombre: str, catalogo_repuestos: List[str],
                 tripulacion: int, pasaje: int, ubicacion: UbicacionEnum):
        super().__init__(identificador_combate, clave_transmision, nombre, catalogo_repuestos)
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.ubicacion = ubicacion

    def mostrar_info(self) -> str:
        return (f"Estación Espacial '{self.nombre}' ({self._identificador_combate}) | "
                f"Trip: {self.tripulacion}, Pasaje: {self.pasaje}, Ubic: {self.ubicacion.value}")

    def solicitar_repuesto(self, repuesto_nombre: str) -> str:
        return f"Estación {self.nombre} solicita repuesto '{repuesto_nombre}' al Comando Central."

class NaveEstelar(Nave):
    """Nave estelar con tripulación, pasaje y clase (Ejecutor, Eclipse, Soberano)."""
    
    def __init__(self, identificador_combate: str, clave_transmision: int,
                 nombre: str, catalogo_repuestos: List[str],
                 tripulacion: int, pasaje: int, clase: ClaseNaveEnum):
        super().__init__(identificador_combate, clave_transmision, nombre, catalogo_repuestos)
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.clase = clase

    def mostrar_info(self) -> str:
        return (f"Nave Estelar '{self.nombre}' ({self._identificador_combate}) | "
                f"Clase: {self.clase.value}, Trip: {self.tripulacion}, Pasaje: {self.pasaje}")

    def solicitar_repuesto(self, repuesto_nombre: str) -> str:
        return f"Nave {self.nombre} solicita repuesto '{repuesto_nombre}'."
    


class CazaEstelar(Nave):
    """Caza estelar con dotación (sin tripulación ni pasaje adicional)."""
    
    def __init__(self, identificador_combate: str, clave_transmision: int,
                 nombre: str, catalogo_repuestos: List[str], dotacion: int):
        super().__init__(identificador_combate, clave_transmision, nombre, catalogo_repuestos)
        self.dotacion = dotacion

    def mostrar_info(self) -> str:
        return f"Caza Estelar '{self.nombre}' ({self._identificador_combate}) | Dotación: {self.dotacion}"

    def solicitar_repuesto(self, repuesto_nombre: str) -> str:
        return f"Caza {self.nombre} solicita repuesto '{repuesto_nombre}'."
    



    """Ya han sido añadidos las enumeraciones, respuesto, almacen y las unidades de combate"""


class Usuario(ABC):
    """Clase base abstracta para los usuarios del sistema."""
    
    def __init__(self, nombre: str, id_usuario: str):
        self.nombre = nombre
        self.id_usuario = id_usuario

    @abstractmethod
    def login(self) -> str:
        pass


class Comandante(Usuario):
    """Comandante de una nave. Puede consultar y adquirir repuestos."""
    
    def __init__(self, nombre: str, id_usuario: str, nave_asignada: Nave):
        super().__init__(nombre, id_usuario)
        self.nave_asignada = nave_asignada

    def login(self) -> str:
        return f"Comandante {self.nombre} (ID: {self.id_usuario}) ha accedido al sistema."

    def consultar_stock(self, almacen: Almacen, repuesto_nombre: str) -> str:
        """Consulta el stock de un repuesto en un almacén."""
        repuesto = almacen.buscar_repuesto(repuesto_nombre)
        if repuesto:
            return f"Stock de '{repuesto_nombre}': {repuesto.get_cantidad()} unidades."
        return f"Repuesto '{repuesto_nombre}' no encontrado en el almacén."

    def adquirir_repuesto(self, almacen: Almacen, repuesto_nombre: str, unidades: int) -> str:
        """Adquiere repuestos para la nave asignada."""
        repuesto = almacen.buscar_repuesto(repuesto_nombre)
        if not repuesto:
            return f"El repuesto '{repuesto_nombre}' no existe."
        try:
            repuesto.reducir_stock(unidades)
            return f"Adquiridas {unidades} unidades de '{repuesto_nombre}'. Nuevo stock: {repuesto.get_cantidad()}"
        except ValueError as e:
            return f"Error al adquirir repuesto: {e}"

class OperarioAlmacen(Usuario):
    """Operario de almacén. Puede mantener catálogo y stock."""
    
    def __init__(self, nombre: str, id_usuario: str, almacen_asignado: Almacen):
        super().__init__(nombre, id_usuario)
        self.almacen_asignado = almacen_asignado

    def login(self) -> str:
        return f"Operario {self.nombre} (ID: {self.id_usuario}) ha accedido al sistema."

    def mantener_catalogo(self, repuesto: Repuesto) -> str:
        """Añade un nuevo repuesto al catálogo del almacén."""
        self.almacen_asignado.añadir_repuesto(repuesto)
        return f"Repuesto '{repuesto.nombre}' añadido al catálogo de {self.almacen_asignado.nombre}."

    def mantener_stock(self, repuesto_nombre: str, unidades_a_añadir: int) -> str:
        repuesto = self.almacen_asignado.buscar_repuesto(repuesto_nombre)
        if not repuesto:
            return f"Error: Repuesto '{repuesto_nombre}' no encontrado."
        # Simulación: no modificamos directamente, avisamos.
        return f"Función no implementada: no se puede modificar stock directamente por privacidad."