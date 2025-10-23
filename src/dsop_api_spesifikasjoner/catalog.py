"""Module for Catalog class."""
import hashlib
from typing import List


class API:
    """Class representing a json dataservice (API)."""

    def __init__(self, url: str) -> None:
        """Inits an API."""
        self.identifier = "https://dataservice-publisher.digdir.no/dataservices/{id}"
        self.url = url
        self.conformsTo: List[str] = []
        self.publisher = ""


class Catalog:
    """Class representing a json dataservice catalog."""

    def __init__(self, production: bool) -> None:
        """Inits a catalog with fixed values."""
        self.production = production
        self.apis: List[API] = []
        
        if production:
            self.identifier = "https://dataservice-publisher.digdir.no/catalogs/production"
            self.title = "Production Dataservice Catalog"
            self.description = "Production catalog for dataservices"
        else:
            self.identifier = "https://dataservice-publisher.digdir.no/catalogs/staging"
            self.title = "Staging Dataservice Catalog"
            self.description = "Staging catalog for dataservices"
        
        self.publisher = "digdir.no"
        self.language = "en"
