from domain.entities.hosts import Host
from domain.repositories.hosts_repository import HostRepository


class GetHostsUseCase:
    def __init__(self, hosts_repository: HostRepository):
        self.hosts_repository = hosts_repository

    def execute_get_all_hosts(self) -> list[Host]:
        return self.hosts_repository.get_all_hosts()

    def execute_get_host_by_id(self, id: int) -> Host:
        return self.hosts_repository.get_host_by_id(id)

