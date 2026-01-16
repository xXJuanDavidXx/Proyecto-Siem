from domain.entities.hosts import Host
from domain.repositories.hosts_repository import HostRepository


class UpdateHostUseCase:
    def __init__(self, hosts_repository: HostRepository):
        self.hosts_repository = hosts_repository

    def execute(self, host: Host) -> Host:
        return self.hosts_repository.update_host(host)


    
        
