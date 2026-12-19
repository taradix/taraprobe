"""Integration tests for the prometheus service."""

import pytest


@pytest.mark.parametrize("job", ["cadvisor", "node"])
def test_prometheus_scrapes_the_host(prometheus, job):
    """Prometheus should scrape the host's metrics."""
    assert prometheus.health(job) == {"up"}


def test_prometheus_labels_federated_series_with_the_host(prometheus):
    """Prometheus should label the series another Prometheus federates with its host."""
    prometheus.health("node")

    samples = prometheus.federate('{job="node"}')

    assert {sample.labels.get("host") for sample in samples} == {"dev"}
