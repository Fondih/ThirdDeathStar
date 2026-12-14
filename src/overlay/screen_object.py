import os
import pygame as pg
from rendering.renderer import Renderer


class ScreenObject:
    _texture = None

    def __init__(self, pos, scaler, rot):
        self.pos = pos
        self.size = self.create_texture_size()
        cls = type(self)
        if cls._texture is None:
            cls._texture = self.create_texture()
        self.collider = self.create_collider()
        self.image = self.create_image()

    @classmethod
    def create_namespace(cls):
        return "overlay/"

    @classmethod
    def create_texture_size(cls):
        return 1, 1

    @classmethod
    def get_texture(cls):
        return cls._texture

    def create_texture(self, colorkey_custom="black"):
        try:
            img = pg.image.load("assets/textures/overlay/" + self.create_namespace() + self.create_name() + ".png").convert_alpha()
            img.set_colorkey(colorkey_custom)

            return img
        except FileNotFoundError:
            print("\033[31m" + "Cannot load image:" + self.create_namespace() + self.create_name() + "\033[0m")

            return pg.image.load("assets/textures/missing_texture.png").convert()

    def create_image(self):
        img = self.get_texture()
        img = pg.transform.scale(img, self.create_texture_size())

        return img

    def create_collider(self):
        pass

    def change_pos(self, pos):
        self.pos = pos
        self.collider.update(pos)

    def update(self):
        pass

    def render(self, layer, cam):
        pass