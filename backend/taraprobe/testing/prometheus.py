"""Prometheus fixtures."""

import json
from urllib.parse import urlencode
from urllib.request import urlopen

import pytest
from attrs import define
from hamcrest import is_in, is_not
from prometheus_client.parser import text_string_to_metric_families
from pytest_xdocker.docker import DockerContainer
from pytest_xdocker.retry import retry


@define
class Prometheus:
    """Prometheus service, queried through its HTTP API."""

    service: DockerContainer

    @property
    def url(self):
        """URL of the API on the compose network, where Prometheus's port isn't published."""
        return f"http://{self.service.ip}:9090/api/v1"

    def federate(self, match):
        """Return the samples another Prometheus federates with match."""
        url = f"{self.url.removesuffix('/api/v1')}/federate?{urlencode({'match[]': match})}"
        with urlopen(url) as response:  # noqa: S310
            families = text_string_to_metric_families(response.read().decode())
            return [sample for family in families for sample in family.samples]

    def targets(self, job):
        """Return the active targets of job."""
        with urlopen(f"{self.url}/targets?state=active") as response:  # noqa: S310
            targets = json.load(response)["data"]["activeTargets"]
        return [target for target in targets if target["labels"]["job"] == job]

    def health(self, job):
        """Return the health of job's targets, up or down, once Prometheus has discovered and scraped them."""

        def current():
            return {target["health"] for target in self.targets(job)}

        return retry(current).until(is_not(is_in([set(), {"unknown"}])))


@pytest.fixture(scope="session")
def prometheus(prometheus_service):
    """Prometheus fixture."""
    return Prometheus(prometheus_service)
