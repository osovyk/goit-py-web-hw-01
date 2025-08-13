from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Base vehicle."""

    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self) -> None:
        """Start engine."""
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.make} {self.model}"


class Car(Vehicle):
    """Car."""

    def __init__(self, make: str, model: str) -> None:
        super().__init__(make, model)

    def start_engine(self) -> None:
        print(f"{self}: Двигун запущено")


class Motorcycle(Vehicle):
    """Motorcycle."""

    def __init__(self, make: str, model: str) -> None:
        super().__init__(make, model)

    def start_engine(self) -> None:
        print(f"{self}: Мотор заведено")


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

    SPEC_SUFFIX = ""

    def _with_spec(self, model: str) -> str:
        return f"{model} {self.SPEC_SUFFIX}".strip()

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, self._with_spec(model))

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, self._with_spec(model))


class USVehicleFactory(_RegionAwareFactory):
    SPEC_SUFFIX = "(US Spec)"


class EUVehicleFactory(_RegionAwareFactory):
    SPEC_SUFFIX = "(EU Spec)"


def main() -> None:
    us_factory = USVehicleFactory()
    eu_factory = EUVehicleFactory()

    vehicle1 = us_factory.create_car("Ford", "Mustang")
    vehicle2 = eu_factory.create_motorcycle("Harley-Davidson", "Sportster")

    vehicle1.start_engine()
    vehicle2.start_engine()


if __name__ == "__main__":
    main()
