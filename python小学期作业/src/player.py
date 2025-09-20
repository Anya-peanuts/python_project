import pygame
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, RED, BLUE, GRAVITY, JUMP_STRENGTH, PLAYER_SPEED

class Player:
    # 初始化
    def __init__(self, ground_y):

        # 血量系统
        self.max_health = 3
        self.current_health = self.max_health
        self.invulnerable = False
        self.invulnerable_timer = 0
        self.invulnerable_duration = 120  # 2秒无敌时间（假设60FPS）

        self.debug_collision = False  # 默认关闭调试显示

        # 初始位置
        self.x = 100             # 玩家左侧出现的位置
        self.y = ground_y - 60   # 玩家垂直位置
        self.width = 80      # 玩家宽度
        self.height = 120        # 玩家高度
    

        # 物理属性
        self.vel_y = 0           # 初始垂直速度
        self.jumping = False     # 是否处于跳跃状态
        self.on_ground = True    # 是否在地面
        self.on_platform = False  # 是否在平台上
        self.ground_y = ground_y # 地面y坐标引用
        self.vel_x = 0           # 初始水平速度
        self.move_speed = PLAYER_SPEED  # 水平移动速度
        self.max_x = SCREEN_WIDTH - self.width # 右边界
        self.min_x = 0               # 左边界

        # 动画属性
        self.animation_frame = 0 # 当前动画帧属性
        self.animation_timer = 0 # 动画计时器
        self.sprites = {} # 创建存储角色状态的字典
        self.load_sprites()
        self.current_sprite = 'run1' # 当前角色状态
        self.facing_direction = 1 # 初始面向方向，1为右，-1为左
        self.coins_collected = 0
    # 玩家形象
    def load_sprites(self):
        sprite_sheet = pygame.image.load("assets/images/character_sprites.png")# 导入角色图片
        sprite_width = sprite_sheet.get_width() // 3 # 由于是一张大图，需要将其切分为多个小图
        sprite_height = sprite_sheet.get_height()
            
        self.sprites['run1'] = sprite_sheet.subsurface((0, 0, sprite_width, sprite_height)) 
        self.sprites['jump'] = sprite_sheet.subsurface((sprite_width, 0, sprite_width, sprite_height))
        self.sprites['run2'] = sprite_sheet.subsurface((sprite_width * 2, 0, sprite_width, sprite_height))
        self.sprites['run3'] = self.sprites['jump']
            
        for key in self.sprites:
            self.sprites[key] = pygame.transform.scale(self.sprites[key], (self.width, self.height))
    # 玩家运动逻辑
    def update(self, ground_y, obstacle_manager=None):
        # 水平移动
        self.x += self.vel_x
    
        # 边界检查
        if self.x < self.min_x:
            self.x = self.min_x
        elif self.x > self.max_x:
            self.x = self.max_x
    
        # 检查是否在平台上
        player_rect = self.get_collision_rect()
        on_platform = False
        if obstacle_manager:
            on_platform = obstacle_manager.is_player_on_platform(player_rect)

        # 根据平台状态应用重力
        if not on_platform and not self.on_ground:
            self.vel_y += GRAVITY
    
        # 更新垂直位置
        self.y += self.vel_y
    
        # 地面碰撞检测
        if not on_platform:
            if self.y >= ground_y - self.height:
                self.y = ground_y - self.height
                self.vel_y = 0
                self.jumping = False
                self.on_ground = True
            else:
                self.on_ground = False
        else:
            # 在平台上
            self.on_ground = True
            if self.vel_y > 0:
                self.vel_y = 0

        if self.invulnerable:
            self.invulnerable_timer -= 1
            if self.invulnerable_timer <=0:
                self.invulnerable = False
    
        self.update_animation()
    # 动画状态更新
    def update_animation(self):
        # 跳跃时检测
        if not self.on_ground and not self.on_platform:
            self.current_sprite = 'jump'
        else:
            # 行走时循环播放
            self.animation_timer += 1
            if self.animation_timer >= 12: # 每12帧切换一次
                if self.current_sprite == 'run1':
                    self.current_sprite = 'run2'
                elif self.current_sprite == 'run2':
                    self.current_sprite = 'run3'
                else:
                    self.current_sprite = 'run1'
                self.animation_timer = 0

    # 玩家向左移动时，速度为负，方向为-1
    def move_left(self):
        self.vel_x = -self.move_speed
        self.facing_direction = -1

    # 玩家向右移动时，速度为正，方向为1
    def move_right(self):
        self.vel_x = self.move_speed
        self.facing_direction = 1

    # 停止水平移动
    def stop_horizontal_movement(self):
        self.vel_x = 0

    # 玩家跳跃
    def jump(self):
        if self.on_ground or self.on_platform:
            self.vel_y = JUMP_STRENGTH
            self.jumping = True
            self.on_ground = False
            self.on_platform = False


    # 绘制玩家
    def draw(self, screen):
        sprite = self.sprites[self.current_sprite]
        if self.facing_direction == -1:
            # 水平翻转角色
            sprite = pygame.transform.flip(sprite, True, False) # 图片 水平翻转(true) 不进行垂直翻转（false）
        screen.blit(sprite, (self.x, self.y))# blit绘制函数

        # 绘制碰撞矩形
        if self.debug_collision:
            collision_rect = self.get_collision_rect()
            pygame.draw.rect(screen, (0, 255, 0), collision_rect, 2)  # 绿色边框

    # 人物碰撞盒
    def get_collision_rect(self):
        return pygame.Rect(
            self.x+10,
            self.y+20,
            self.width-35,
            self.height-40
        )

    # 玩家受伤
    def take_damage(self):
        if not self.invulnerable and self.current_health >0:
            self.current_health -= 1
            self.invulnerable = True
            self.invulnerable_timer = self.invulnerable_duration
            return True # 受伤了
        return False
    
    # 检查玩家是否死亡
    def is_dead(self):
        return self.current_health<=0
    
    # 重置血量
    def reset_health(self):
        self.current_health = self.max_health
        self.invulnerable = False
        self.invulnerable_timer = 0

    # 金币收集
    def collect_coin(self):
        self.coins_collected += 1

    # 重置金币
    def reset_coins(self):
        self.coins_collected = 0