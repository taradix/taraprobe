"""Integration tests for the prometheus service."""


def test_prometheus_scrapes_the_host(prometheus):
    """Prometheus should scrape the host's metrics."""
    assert prometheus.health("node") == {"up"}


def test_prometheus_labels_federated_series_with_the_host(prometheus):
    """Prometheus should label the series another Prometheus federates with its host."""
    prometheus.health("node")

    samples = prometheus.federate('{job="node"}')

    assert {sample.labels.get("host") for sample in samples} == {"dev"}
