import ipaddress
from domain.entities.hosts import Host
from domain.repositories.hosts_repository import HostRepository
from application.DTOs.host_dtos import HostDTO
from datetime import datetime
import ipaddress


class CreateHostUseCase:
    
    def __init__(self, hosts_repository: HostRepository):
        self.host_repository = hosts_repository


    def execute(self, host_dto: HostDTO):

        try:
            hostname = host_dto.hostname
            ip = ipaddress.IPv4Address(host_dto.ip)
            created_at = datetime.now()

            host = Host(hostname, ip, created_at)
            return self.host_repository.host_register(host)

        except Exception as e:
            raise Exception(f"Error al crear el host: {e}")



 





