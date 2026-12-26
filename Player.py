class Player:
    def __init__(self, x: int, y: int, speed: int):
        self.x = x
        self.y = y
        self.speed = speed
        self.Lives = 3
        self._cooldown = 0.0 #leading _ signals "private"

    def move_right(self) -> None:
        self.x += self.speed

    def can_shoot(self) -> bool:
        return self._cooldown <= 0
    
