from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime

### Usuarios y hosts

class BaseUser(SQLModel):
    username: str
    password_hash: str
    role: str | None = Field(default=None)


class User(BaseUser, table=True):
    id: int = Field(default=None, primary_key=True)


##Creo que la parte de crear usuario no la manejo aqui si no en el dominio con basemodel de pydantic


class BaseHost(SQLModel):
    hostname: str
    ip: str
    created_at: datetime | None = Field(default=None)
    last_seen: datetime | None = Field(default=None)
    auth_token: str | None = Field(default=None) #PENSAR EN COMO MANEJAR ESTE TOKEN PARA QUE EL AGENTE SE PUEDA AUTENTICAR PARA INTERACTUAR CON LOS ENDPOINTS 

class Host(BaseHost, table=True):
    id: int = Field(default=None, primary_key=True)
    events: list["Event"] = Relationship(back_populates="host") # Relacion uno a muchos events
    alerts: list["Alerts"] = Relationship(back_populates="host")


## EVENTOS de seguridad

class BaseEvent(SQLModel):
    event_type: str
    description: str # DESCRIPCION DEL EVENTO EN BASE A LA REGLA
    severity: str # SEVERIDAD DEL EVENTO (low/medium/high)
    origen: str # ORIGEN DE EL EVENTO, SNORT, FIL2BAN O OTRO (/etc/fail2ban/jail.conf)
    timestamp: datetime
    

class BaseAlerts(SQLModel):
    nivel: str # WARNING, CRITICAL
    status: bool
    timestamp: datetime
    message: str ## Determinar el mensaje en base a la aplicacion que genero la alerta


class Alerts(BaseAlerts, table=True):
    id: int = Field(default=None, primary_key=True)
    host_id: int | None = Field(default=None, foreign_key="host.id")
    
    host: Host = Relationship(back_populates="alerts")
    events: list["Event"] = Relationship(back_populates="alert") # LAS ALERTAS VAN A TENER QUE PRIORIZARSE POR CRITICIDAD (tambien se tiene que investigar sobre la forma de clasificar los eventos.)
    #Tambien creo conveniente pensar cada cuanto se genera una nueva alerta de un mismo tipo para evitar generar alertas repetidas un mismo dia
    #Tambien creo conveniente pensar en como se va a manejar la eliminacion de alertas en caso de falso positivo.
    #en caso de que el evento se resuelva, la alerta se desactiva.

class Event(BaseEvent, table=True):
    id: int = Field(default=None, primary_key=True)
    host_id: int | None = Field(default=None, foreign_key="host.id")
    alert_id: int | None = Field(default=None, foreign_key="alerts.id")
    
    host: Host = Relationship(back_populates="events")
    alert: "Alerts" | None = Relationship(back_populates="events")








