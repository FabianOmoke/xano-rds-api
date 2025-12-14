import os

# config.py

# Xano base API URL (can be changed here or via environment)
XANO_BASE_URL = os.getenv("XANO_BASE_URL", "https://xwkb-ukzd-k8cr.n7d.xano.io/api:PmoBi6ZM")


class Settings:
    """Lightweight settings object that reads from environment.

    We avoid depending on `BaseSettings` from pydantic to keep startup
    import-time simple and deterministic (pydantic v2 moved BaseSettings).
    """

    def __init__(self) -> None:
        self.rds_url: str = os.getenv("RDS_URL", "local")


settings = Settings()
