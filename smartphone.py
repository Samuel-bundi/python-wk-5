class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self._storage = storage
        self.__battery = 100

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        return f"{self.model} charged to {self.__battery}%"

    def use(self, hours):
        drain = hours * 10
        if self.__battery - drain < 0:
            return f"{self.model} has no battery left!"
        else:
            self.__battery -= drain
            return f"Used {hours}h. Battery now at {self.__battery}%"

    def get_battery(self):
        return f"{self.model} battery: {self.__battery}%"


class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def use(self, hours):
        drain = hours * 20
        return f"Gaming mode: {super().use(hours)}"


class CameraPhone(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        return f"{self.model} took a {self.camera_megapixels}MP photo!"
