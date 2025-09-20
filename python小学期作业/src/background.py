import pygame
import random
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT

class MultiEnvironmentBackground:
    # 初始化
    def __init__(self):
        self.scroll_x = 0                           # 背景水平滚动量
        self.scroll_speed = 3                       # 背景滚动速度(像素/帧)
        self.current_environment = 0                # 当前环境索引
        self.transition_distance = 5000             # 环境切换距离
        self.transition_progress = 0                # 切换进度
        self.environments = []                      # 环境列表
        self.load_environments()                    # 调用加载环境方法
        self.ground_y = SCREEN_HEIGHT - 100         # 地面y坐标

    # 加载不同环境图片
    def load_environments(self):
        # 路径 环境名称 地面颜色
        environments_data = [
            ("assets/images/forest_background.png", "森林", (139, 69, 19)),
            ("assets/images/desert_background.png", "沙漠", (205, 133, 63)),
            ("assets/images/snow_background.png", "雪原", (255, 255, 255)),
            ("assets/images/big_east_north.png", "大东北", (255, 255, 255))
        ]
        
        for path, name, color in environments_data:
            bg = pygame.image.load(path)
            bg = pygame.transform.scale(bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
            self.environments.append({
                'image': bg,
                'name': name,
                'ground_color': color
            })
            
    # 背景滚动和切换实现
    def update(self):
        self.scroll_x -= self.scroll_speed # 背景向左水平移动
        self.transition_progress += self.scroll_speed # 当前环境进度加载 
        
        if self.transition_progress >= self.transition_distance:
            self.transition_progress = 0        # 重置进度
            self.current_environment = (self.current_environment + 1) % len(self.environments) # 切换至下一环境(需要更改，目前为循环)
        
        if self.scroll_x <= -SCREEN_WIDTH: # 当背景完全滚出屏幕
            self.scroll_x = 0 # 重置滚动位置

    # 绘制当前环境背景
    def draw(self, screen):    
        current_env = self.environments[self.current_environment]
        tiles_needed = 2 # 全屏背景只需2个瓦片
        
        for i in range(tiles_needed):
            x_pos = self.scroll_x + (i * SCREEN_WIDTH)
            if x_pos > -SCREEN_WIDTH and x_pos < SCREEN_WIDTH:
                screen.blit(current_env['image'], (x_pos, 0))
        
        if self.transition_progress > self.transition_distance - 200:
            self.draw_transition_effect(screen)

    # 环境切换过渡效果
    def draw_transition_effect(self, screen):
        transition_alpha = int(((self.transition_progress - (self.transition_distance - 200)) / 200) * 100) # 设置透明度在最后200像素内从0-100
        transition_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)) # 创建一个新的表面用于过渡
        transition_surface.set_alpha(transition_alpha) # 设置新表面的透明度
        
        next_env_index = (self.current_environment + 1) % len(self.environments) # 计算下一个环境索引(目前仍是循环，后期需要更改)
        transition_surface.blit(self.environments[next_env_index]['image'], (0, 0))# 在新表面上绘制下一个环境
        screen.blit(transition_surface, (0, 0)) # 将过渡面绘制在屏幕上

    def get_ground_y(self):
        return self.ground_y

    def get_current_environment_name(self):
        return self.environments[self.current_environment]['name']

    def set_speed(self, speed):
        self.scroll_speed = max(0, min(speed, 20))