import pygame
import globalconfig
import surfaces.button

def create_confirm_button():
    return surfaces.button.Button(725, 700, 150, 50, (220, 50, 120), "confirm", on_click=on_click)
