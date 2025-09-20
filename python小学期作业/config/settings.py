import pygame

#初始化pygame
pygame.init()

# 游戏设置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# 颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
GREEN = (0, 200, 0)

#游戏参数
GRAVITY = 0.9
JUMP_STRENGTH = -20
PLAYER_SPEED = 5
GROUND_OFFSET = 100
