import arcade
import math
import random
from pyglet.graphics import Batch

from scripts.hero import Hero
from scripts.bullet import Bullet
from scripts.globals import HEIGHT, WIDTH


class Game(arcade.Window):
    def __init__(self, title: str):
        super().__init__(WIDTH, HEIGHT, title, resizable=False)
        self.background_color = arcade.color.WHITE
        self.bg_texture = arcade.load_texture(
            ":resources:/images/backgrounds/abstract_1.jpg"
        )

    def setup(self):
        self.__time = 0
        self.batch = None

        self.hero = Hero()

        self.player_list = arcade.SpriteList()
        self.player_list.append(self.hero)

        self.bullet_list = arcade.SpriteList()
        self.all_sprites = arcade.SpriteList()

        self.enemies = []

        self.can_shoot = True
        self.shoot_cooldown = 1.0

        self.bullet_speed = 500

        self.keys_pressed = set()

        arcade.schedule(self.spawn_enemy, 2.0)

    def on_key_press(self, key, modifiers):
        self.keys_pressed.add(key)

    def on_key_release(self, key, modifiers):
        if key in self.keys_pressed:
            self.keys_pressed.remove(key)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT and self.can_shoot:
            bullet = Bullet(
                self.hero.center_x,
                self.hero.center_y,
                x,
                y,
            )
            self.bullet_list.append(bullet)

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rect(
            self.bg_texture,
            arcade.rect.XYWH(
                WIDTH // 2,
                HEIGHT // 2,
                WIDTH,
                HEIGHT,
            ),
        )
        self.batch.draw()

        for e in self.enemies:
            arcade.draw_circle_filled(
                e["x"],
                e["y"],
                e["radius"],
                e["color"],
            )

        self.all_sprites.draw()
        self.bullet_list.draw()
        self.player_list.draw()

    def on_update(self, delta_time):
        self.__time += delta_time
        self.batch = Batch()
        if arcade.key.SPACE in self.keys_pressed:
            self.fonts = arcade.Text(
                f"{self.__time:.2f} сек",
                10,
                30,
                arcade.color.BLACK,
                16,
                batch=self.batch,
            )

        self.player_list.update(delta_time, self.keys_pressed)
        self.bullet_list.update()
        self.player_list.update_animation(delta_time)

        for enemy in self.enemies:
            dx = self.hero.center_x - enemy["x"]
            dy = self.hero.center_y - enemy["y"]
            dist = max(0.1, math.sqrt(dx**2 + dy**2))
            enemy["x"] += dx / dist * enemy["speed"] * delta_time
            enemy["y"] += dy / dist * enemy["speed"] * delta_time

    def on_close(self):
        arcade.unschedule(self.spawn_enemy)
        super().on_close()

    def spawn_enemy(self, deltatime):
        enemy = {
            "x": random.randint(0, WIDTH),
            "y": random.randint(0, HEIGHT),
            "radius": 15,
            "color": arcade.color.GREEN,
            "life": 2.0,
            "speed": random.uniform(50, 150),
        }
        self.enemies.append(enemy)

    def reload_weapon(self, deltatime):
        self.can_shoot = True
        arcade.unschedule(self.reload_weapon)


def main():
    game = Game("Game name")
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()
