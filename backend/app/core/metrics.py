from prometheus_client import CollectorRegistry, Counter, Histogram


class ApplicationMetrics:
    def __init__(self) -> None:
        self.registry = CollectorRegistry()
        self.requests = Counter(
            "medic_lite_http_requests_total",
            "Completed HTTP requests",
            ("method", "route", "status_code"),
            registry=self.registry,
        )
        self.duration = Histogram(
            "medic_lite_http_request_duration_seconds",
            "HTTP request duration in seconds",
            ("method", "route"),
            registry=self.registry,
        )
