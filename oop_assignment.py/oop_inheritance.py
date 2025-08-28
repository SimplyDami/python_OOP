# Parent Class
class Smartphone:
    def __init__(self, brand, model, storage, color):
        self.brand = brand
        self.model = model
        self.color = color
        self._storage = storage  # Encapsulation: storage is 'protected'
    
    def call(self, number):
        print(f"{self.brand} {self.model} {self.color} is calling {number}")
    
    def get_storage(self):
        return f"{self.brand} {self.model} {self.color} has {self._storage}GB storage."


# Child Class (Inheritance + Polymorphism)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, color, gpu):
        super().__init__(brand, model, storage, color)  # Inherit parent attributes
        self.gpu = gpu
    
    # Polymorphism: overriding method
    def call(self, number):
        print(f"{self.brand} {self.model} (Gaming Mode) is voice-chatting with {number}")

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with {self.gpu} GPU")
        

# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, "Blue")
gaming1 = GamingPhone("Asus", "ROG Phone 6", 512, "Black", "Adreno 730")

# Use methods
phone1.call("08012345678")
print(phone1.get_storage())

gaming1.call("07098765432")  # Polymorphic behavior
gaming1.play_game("PUBG")