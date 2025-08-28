class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage   

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def get_storage(self):
        return self.__storage

    def set_storage(self, new_storage):
        if new_storage > 0:
            self.__storage = new_storage
        else:
            print("Storage must be positive!")

class SmartPhoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"Taking a {self.camera_megapixels}MP photo with {self.brand} {self.model}!")

phone1 = SmartPhoneWithCamera("Apple", "iPhone 15", 256, 48)
phone1.call("123-456-7890")
phone1.take_photo()
print("Storage:", phone1.get_storage())
phone1.set_storage(512)
print("Updated Storage:", phone1.get_storage())
