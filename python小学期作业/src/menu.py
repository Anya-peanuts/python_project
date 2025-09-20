import pygame
import math
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, RED, BLUE, GRAVITY, JUMP_STRENGTH, PLAYER_SPEED

class MenuState:
    def __init__(self, screen, font, small_font):
        self.screen = screen
        self.font = font
        self.small_font = small_font
        self.selected_option = 0
        self.menu_options = ["Start", "Exit"]
        
        # 加载背景图片（可选）
        try:
            self.menu_bg = pygame.image.load("assets/images/menu_background.png")
            self.menu_bg = pygame.transform.scale(self.menu_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
        except pygame.error:
            self.menu_bg = None
        
        # 游戏标题
        self.title = "Rush Adventure"
        self.title_font = pygame.font.Font(None, 72)
        
        # 动画效果
        self.title_bounce = 0
        self.menu_alpha = 255

    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                self.selected_option = (self.selected_option - 1) % len(self.menu_options)
            elif event.key == pygame.K_x:
                self.selected_option = (self.selected_option + 1) % len(self.menu_options)
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                return self.menu_options[self.selected_option]
        return None

    def update(self):
        # 标题跳动动画
        self.title_bounce = (pygame.time.get_ticks() // 10) % 360
        
    def draw(self):
        # 绘制背景
        if self.menu_bg:
            self.screen.blit(self.menu_bg, (0, 0))
        else:
            # 渐变背景
            for y in range(SCREEN_HEIGHT):
                color_value = int(50 + (y / SCREEN_HEIGHT) * 100)
                pygame.draw.line(self.screen, (0, color_value, color_value * 2),
                               (0, y), (SCREEN_WIDTH, y))
        
        # 绘制标题（带动画效果）
        bounce_offset = int(10 * abs(math.cos(math.radians(self.title_bounce))))  # 修改这行
        title_surface = self.title_font.render(self.title, True, (255, 255, 255))
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 150 + bounce_offset))
        
        # 标题阴影
        shadow_surface = self.title_font.render(self.title, True, (50, 50, 50))
        shadow_rect = shadow_surface.get_rect(center=(SCREEN_WIDTH // 2 + 3, 153 + bounce_offset))
        self.screen.blit(shadow_surface, shadow_rect)
        self.screen.blit(title_surface, title_rect)
        
        # 绘制菜单选项
        start_y = SCREEN_HEIGHT // 2 + 50
        for i, option in enumerate(self.menu_options):
            color = (255, 255, 100) if i == self.selected_option else (200, 200, 200)
            text_surface = self.font.render(option, True, color)
            text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, start_y + i * 60))
            
            # 选中项的特效
            if i == self.selected_option:
                pygame.draw.rect(self.screen, (100, 100, 100, 50), 
                               text_rect.inflate(40, 20), border_radius=10)
            
            self.screen.blit(text_surface, text_rect)
        
        # 绘制控制说明
        instructions = [
            "↑↓ Options",
            "space comfirm",
            "playing: space:jump, A/D:move"
        ]
        
        for i, instruction in enumerate(instructions):
            text_surface = self.small_font.render(instruction, True, (150, 150, 150))
            text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100 + i * 25))
            self.screen.blit(text_surface, text_rect)