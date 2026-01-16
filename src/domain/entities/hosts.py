from dataclasses import dataclass
from datetime import datetime, timedelta
import ipaddress

@dataclass
class Host: 
    hostname: str
    ip: ipaddress.IPv4Address 
    created_at: datetime
    id : int | None = None
    last_seen: datetime | None = None
    auth_token_hash: str | None = None  #nota para mi, tengo la duda de como va a ser el token_hash, en un principio pense usar jwt para no tener que pensar varias formas de autenticacion. Pero puede que implemente otra manera simplementa vildando un hash o HMAC, pensar cual es mejor porque y que elegir
        

    def update_last_seen(self, set_last_seen: datetime):
        """Actualiza la ultima actividad de un host"""
        self.last_seen = set_last_seen


    def is_active(self) -> bool:
        """
        Verifica que el host este activo y funcionando
        
        nota: Programar la verificacion cada cierto tiempo para en caso de que el tiempo de incatividad sea mayor generar una alerta.
        """
        if self.last_seen is None:
            return False
        
        now = datetime.now()
        return now - self.last_seen < timedelta(minutes=10) # Siempre que pasen 10 minutos el host se considera inactivo 
    
         
