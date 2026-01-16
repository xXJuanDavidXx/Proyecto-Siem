from abc import ABC, abstractmethod
from domain.entities.hosts import Host


class HostRepository(ABC):
    """
    Abstraccion logica que representa las funcionalidades para el trabajo con el host 
    """

    @abstractmethod
    def host_register(self, host: Host) -> Host:
        """
        Registra un host y no devuelve nada
        """
        pass

    
    @abstractmethod
    def get_all_hosts(self) -> list[Host]:
        """
        Obtiene todos los hosts 
        """
        pass
    

    @abstractmethod
    def get_host_by_id(self, id: int) -> Host:
        """Recibe un id y devuelve un host""" 
        pass


    @abstractmethod 
    def update_host(self, host: Host) -> Host:
        """
        Recibe un host a actualizar y devuelve uno actualizado
        """
        pass
    

    #PENSAR SI AQUI VA UNA FUNCIONALIDAD QUE AYUDE A GARANTIZAR QUE EL HOST ESTE ACTIVO (Pensar despues) 
    
#Yo comentando obviedades xd
