from abc import ABC, abstractmethod
from typing import Final

from src.logging_config import get_logger

logger = get_logger("vehicle_factory")


class Vehicle(ABC):
    """Base vehicle."""

    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self) -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.make} {self.model}"


class Car(Vehicle):
    """Car."""

    def start_engine(self) -> None:
        logger.info("%s: Двигун запущено", self)


class Motorcycle(Vehicle):
    """Motorcycle."""

    def start_engine(self) -> None:
        logger.info("%s: Мотор заведено", self)


class VehicleFactory(ABC):
    """Abstract factory."""

    @abstractmethod
    def create_car(self, make: str, model: str) -> Car:
        raise NotImplementedError

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        raise NotImplementedError


class _RegionAwareFactory(VehicleFactory):
    """Base regional factory."""

    SPEC_SUFFIX: str = ""

    def _with_spec(self, model: str) -> str:
        return f"{model} {self.SPEC_SUFFIX}".strip()

    def create_car(self, make: str, model: str) -> Car:
        logger.info("Creating car: %s %s", make, model)
        return Car(make, self._with_spec(model))

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        logger.info("Creating motorcycle: %s %s", make, model)
        return Motorcycle(make, self._with_spec(model))


class USVehicleFactory(_RegionAwareFactory):
    SPEC_SUFFIX: Final[str] = "(US Spec)"


class EUVehicleFactory(_RegionAwareFactory):
    SPEC_SUFFIX: Final[str] = "(EU Spec)"


def main() -> None:
    us_factory = USVehicleFactory()
    eu_factory = EUVehicleFactory()

    vehicle1 = us_factory.create_car("Ford", "Mustang")
    vehicle2 = eu_factory.create_motorcycle("Harley-Davidson", "Sportster")

    vehicle1.start_engine()
    vehicle2.start_engine()


if __name__ == "__main__":
    main()
