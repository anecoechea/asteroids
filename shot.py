from circleshape import CircleShape
from constants import SHOT_RADIUS

class Shot:
    def __init__(self, x: int, y: int):
        super.__init__(self, x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        # TODO
        pass

    def update(self, dt: float):
        # TODO
        pass