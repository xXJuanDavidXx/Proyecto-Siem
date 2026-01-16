from domain.entities.hosts import Host as HostEntity
from domain.repositories.hosts_repository import HostRepository
from infrastructure.database.models import Host as HostModel
from infrastructure.database.connection import get_session
from sqlmodel import Session

class SQLmodelHostRepository(HostRepository):
    def __init__(self, session: Session):
        self.session = session # DAVID acordate que la sesion la paso en la presentacion.

    def host_register(self, host: HostEntity):
        host_db = HostModel(
            hostname=host.hostname,
            ip=str(host.ip),
            created_at=host.created_at if host.created_at else None,
            last_seen=host.last_seen if host.last_seen else None,
            auth_token=host.auth_token_hash
            )
        
        self.session.add(host_db)
        self.session.commit()
        self.session.refresh(host_db)
        
        host.id = host_db.id
        return host # qQue quede claro que se esta devolviendo la entidad y no el modelo de base de datos
        
        ## AQUI QUEDO REVISAR MAÑANA Y ENTENDER COMO SEGUIR 








