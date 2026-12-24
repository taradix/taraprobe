"""Service fixtures."""

from functools import partial

import pytest
from pytest_xdocker.compose import ComposeServer, PullPolicy


@pytest.fixture(scope="session")
def compose_server(compose_project_name, process, request):
    """Compose server in its own project, so it doesn't clash with a deployed taraprobe."""
    root = request.config.rootpath.parent
    return partial(
        ComposeServer,
        project=compose_project_name,
        compose_files=[root / "compose.yml"],
        pull=PullPolicy.MISSING,
        process=process,
    )


@pytest.fixture(scope="session")
def cadvisor_service(compose_server):
    """cAdvisor service fixture."""
    server = compose_server("Starting cAdvisor")
    with server.run("cadvisor") as service:
        yield service


@pytest.fixture(scope="session")
def node_exporter_service(compose_server):
    """Node exporter service fixture."""
    server = compose_server("Listening on")
    with server.run("node-exporter") as service:
        yield service


@pytest.fixture(scope="session")
def prometheus_service(compose_server, cadvisor_service, node_exporter_service):
    """Prometheus service fixture, with the exporters it scrapes."""
    server = compose_server("Server is ready to receive web requests.")
    with server.run("prometheus") as service:
        yield service
