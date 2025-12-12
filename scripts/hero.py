import arcade

from .globals import HEIGHT, WIDTH, FaceDirection


class Hero(arcade.Sprite):
    def __init__(self):
        super().__init__()
        # Основные характеристики
        self.scale = 1.0
        self.speed = 300
        self.health = 100

        self.center_x = WIDTH // 2
        self.center_y = HEIGHT // 2

        self.dx = 0
        self.dy = 0

        self.idle_texture = arcade.load_texture(
            ":resources:/images/animated_characters/male_person/malePerson_idle.png"
        )
        self.walk_textures = []
        for i in range(0, 8):
            texture = arcade.load_texture(
                f":resources:/images/animated_characters/male_person/malePerson_walk{i}.png"
            )
            self.walk_textures.append(texture)

        self.texture = self.idle_texture

        self.current_texture = 0
        self.texture_change_time = 0
        self.texture_change_delay = 0.1  # секунд на кадр
        self.is_walking = False
        self.face_direction = FaceDirection.RIGHT

    def update(self, delta_time, keys_pressed):
        """Перемещение персонажа"""
        dx, dy = 0, 0
        if arcade.key.LEFT in keys_pressed:
            dx -= self.speed * delta_time
        if arcade.key.RIGHT in keys_pressed:
            dx += self.speed * delta_time
        if arcade.key.UP in keys_pressed:
            dy += self.speed * delta_time
        if arcade.key.DOWN in keys_pressed:
            dy -= self.speed * delta_time

        if dx != 0 and dy != 0:
            factor = 0.7071
            dx *= factor
            dy *= factor

        self.center_x += dx
        self.center_y += dy

        self.center_x = max(self.width / 2, min(WIDTH - self.width / 2, self.center_x))
        self.center_y = max(
            self.height / 2, min(HEIGHT - self.height / 2, self.center_y)
        )

        self.is_walking = dx or dy
        if dx < 0:
            self.face_direction = FaceDirection.LEFT
        elif dx > 0:
            self.face_direction = FaceDirection.RIGHT

    def update_animation(self, delta_time: float = 1 / 60):
        """Обновление анимации"""
        if self.is_walking:
            self.texture_change_time += delta_time
            if self.texture_change_time >= self.texture_change_delay:
                self.texture_change_time = 0
                self.current_texture += 1
                if self.current_texture >= len(self.walk_textures):
                    self.current_texture = 0
                if self.face_direction is FaceDirection.RIGHT:
                    self.texture = self.walk_textures[self.current_texture]
                else:
                    self.texture = self.walk_textures[
                        self.current_texture
                    ].flip_horizontally()

        else:
            if self.face_direction is FaceDirection.RIGHT:
                self.texture = self.idle_texture
            else:
                self.texture = self.idle_texture.flip_horizontally()
