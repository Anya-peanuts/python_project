import pygame
import random
from config.settings import SCREEN_WIDTH

class Obstacle:
    # 障碍物初始化
    def __init__(self, x, y, sprite, obstacle_type="generic", deadly=False):
        self.debug_collision = False  # 添加调试开关
        self.x = x
        self.y = y
        self.sprite = sprite                   # 障碍物
        self.width = sprite.get_width()        # 障碍物宽度
        self.height = sprite.get_height()      # 障碍物高度
        self.obstacle_type = obstacle_type     # 障碍物类型
        self.deadly = deadly                   # 是否致命
        self.scroll_speed = 3                  # 障碍物速度

    
    # 障碍物位置更新
    def update(self, speed):     
        self.x -= speed

    # 绘制障碍物
    def draw(self, screen):
        screen.blit(self.sprite, (self.x, self.y))
        # 绘制碰撞矩形
        if self.debug_collision:
            collision_rect = self.get_rect()
            color = (255, 0, 0) if self.deadly else (255, 255, 0)  # 红色=致命，黄色=安全
            pygame.draw.rect(screen, color, collision_rect, 2)

    # 获取碰撞矩形
    def get_rect(self):
        return pygame.Rect(self.x+40, self.y+15, self.width-100, self.height-60)

    # 判断障碍物是否超出屏幕
    def is_off_screen(self):
        return self.x + self.width < 0


class Coin:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 40
        self.collected = False
        self.animation_timer = 0
        self.rotation_angle = 0

        self.coin_image = pygame.image.load("assets/images/coin.png")
        self.coin_image = pygame.transform.scale(self.coin_image,(self.width,self.height))

    def update(self,speed):
        self.x -= speed

        self.animation_timer += 1
        self.rotation_angle = (self.animation_timer*3)%360
        
    def draw(self, screen):
        if not self.collected:
            rotated_coin = pygame.transform.rotate(self.coin_image, self.rotation_angle)  # 修正拼写
            rect = rotated_coin.get_rect(center=(self.x + self.width//2, self.y + self.height//2))
            screen.blit(rotated_coin, rect)  
            
    def get_rect(self):
        return pygame.Rect(self.x,self.y,self.width,self.height)
    
    def is_off_screen(self):
        return self.x + self.width<0
class Platform:
    def __init__(self, x, y, sprite):
        self.x = x
        self.y = y
        self.sprite = sprite
        self.width = sprite.get_width()
        self.height = sprite.get_height()
        self.debug_collision = False  # 添加调试开关
    
    def update(self, speed):
        self.x -= speed
    
    def get_rect(self):
        return pygame.Rect(self.x+30, self.y+35, self.width-50, self.height)

    def is_off_screen(self):
        return self.x + self.width < 0

    def draw(self, screen):
        screen.blit(self.sprite, (self.x, self.y))
        
        # 绘制平台碰撞矩形
        if self.debug_collision:
            collision_rect = self.get_rect()
            pygame.draw.rect(screen, (0, 0, 255), collision_rect, 2)  # 蓝色边框
class ObstacleManager:
    def __init__(self):
        self.obstacles = []       # 存储所有障碍物
        self.platforms = []       # 存储所有平台
        self.forest_sprites = []  # 存储森林障碍物
        self.desert_sprites = []  # 存储沙漠障碍物
        self.snow_sprites = []    # 存储雪原障碍物
        self.coins = []           # 添加金币列表
        self.coin_spawn_chance = 0.8 # 生成金币概率
        self.spawn_timer = 0      # 生成障碍物计时器
        self.load_obstacle_sprites()    # 调用障碍物生成方法

    def load_obstacle_sprites(self):
        
        tree_img = pygame.image.load("assets/images/forest_tree.png")
        stump_img = pygame.image.load("assets/images/forest_stump.png") 
        bush_img = pygame.image.load("assets/images/forest_bush.png")


        cactus_img = pygame.image.load("assets/images/desert_cactus.png")
        pyramid_img = pygame.image.load("assets/images/desert_pyramid.png")


        snowman_img = pygame.image.load("assets/images/snow_snowman.png")
        monster_img = pygame.image.load("assets/images/snow_monster.png")
        santam_img = pygame.image.load("assets/images/snow_santa.png")

        wheat_img = pygame.image.load("assets/images/dongbei_wheat.png")
        house_img = pygame.image.load("assets/images/dongbei_house.png")
        door_img = pygame.image.load("assets/images/dongbei_door.png")


        # 缩放到合适大小
        tree_sprite = pygame.transform.scale(tree_img, (200, 160))
        stump_sprite = pygame.transform.scale(stump_img, (200, 160))
        bush_sprite = pygame.transform.scale(bush_img, (130, 110))
        cactus_sprite = pygame.transform.scale(cactus_img, (100, 200))
        pyramid_sprite = pygame.transform.scale(pyramid_img, (180, 160))
        snowman_sprite = pygame.transform.scale(snowman_img, (100, 220))
        monster_sprite = pygame.transform.scale(monster_img, (200, 180))
        santam_sprite = pygame.transform.scale(santam_img, (200, 150))
        wheat_sprite = pygame.transform.scale(wheat_img, (200, 150))
        house_sprite = pygame.transform.scale(house_img, (200, 150))
        door_sprite = pygame.transform.scale(door_img, (200, 150))

        # 添加基础障碍物
        self.forest_sprites = [
            {
                'sprite': tree_sprite,
                'type': 'tree',
                'deadly': True,
                'width':  tree_sprite.get_width(),
                'height': tree_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': stump_sprite,
                'type': 'stump',
                'deadly': True,
                'width': stump_sprite.get_width(),
                'height': stump_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': bush_sprite,
                'type': 'bush',
                'deadly': True,
                'width': bush_sprite.get_width(),
                'height': bush_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            }
        ]
            
            # 尝试加载荆棘和平台
        self.desert_sprites = [
            {
                'sprite': cactus_sprite,
                'type': 'cactus',
                'deadly': True,
                'width': cactus_sprite.get_width(),
                'height': cactus_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': pyramid_sprite,
                'type': 'pyramid',
                'deadly': True,
                'width': pyramid_sprite.get_width(),
                'height': pyramid_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            }
        ]
        self.snow_sprites = [
            {
                'sprite': snowman_sprite,
                'type': 'snowman',
                'deadly': True,
                'width': snowman_img.get_width(),
                'height': snowman_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': monster_sprite,
                'type': 'monster',
                'deadly': True,
                'width': monster_sprite.get_width(),
                'height': monster_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': santam_sprite,
                'type': 'santa',
                'deadly': True,
                'width': santam_sprite.get_width(),
                'height': santam_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            }
        ]
        self.dongbei_sprites = [
            {
                'sprite': wheat_sprite,
                'type': 'wheat',
                'deadly': True,
                'width': wheat_img.get_width(),
                'height': wheat_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': house_sprite,
                'type': 'house',
                'deadly': True,
                'width': house_img.get_width(),
                'height': house_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': door_sprite,
                'type': 'door',
                'deadly': True,
                'width': door_img.get_width(),
                'height': door_sprite.get_height(),
                'spawn_type': 'ground_deadly'
            }

        ]
        thorn_ground_img = pygame.image.load("assets/images/forest_thorn_ground.png")
        platform_img = pygame.image.load("assets/images/forest_platform.png")
        desert_platform = pygame.image.load("assets/images/desert_platform.png")
        snow_platform = pygame.image.load("assets/images/snow_platform.png")

        thorn_ground_sprite = pygame.transform.scale(thorn_ground_img, (160, 80))
        platform_sprite = pygame.transform.scale(platform_img, (200, 60))
        desert_platform_sprite = pygame.transform.scale(desert_platform, (200, 60))
        snow_platform_sprite = pygame.transform.scale(snow_platform, (200, 60))

        self.forest_sprites.extend([
            {
                'sprite': thorn_ground_sprite,
                'type': 'thorn_ground',
                'deadly': True,
                'width': 80,
                'height': 40,
                'spawn_type': 'ground_deadly'
            },
            {
                'sprite': platform_sprite,
                'type': 'platform',
                'deadly': False,
                'width': 200,
                'height': 60,
                'spawn_type': 'aerial'
                }
            ])
        
        self.desert_sprites.extend([
            {
                'sprite': desert_platform_sprite,
                'type': 'desert_platform',
                'deadly': False,
                'width': 200,
                'height': 60,
                'spawn_type': 'aerial'
            }
        ])

        self.snow_sprites.extend([
            {
                'sprite': snow_platform_sprite,
                'type': 'snow_platform',
                'deadly': False,
                'width': 200,
                'height': 60,
                'spawn_type': 'aerial'
            }
        ])
        
    # 障碍物生成逻辑
    def spawn_obstacle(self, current_environment, ground_y, scroll_speed):
        self.spawn_timer += 1
    
        if self.spawn_timer >= 150:
            self.spawn_timer = random.randint(0, 30)
        
            # 根据当前环境选择障碍物
            if current_environment == 0 and self.forest_sprites:
                obstacle_weights = {'ground_deadly': 0.6, 'aerial': 0.3, 'ground': 0.1}
                spawn_type = random.choices(list(obstacle_weights.keys()), weights=list(obstacle_weights.values()))[0]
                available_obstacles = [obs for obs in self.forest_sprites if obs['spawn_type'] == spawn_type]
            elif current_environment == 1 and self.desert_sprites:
                obstacle_weights = {'ground_deadly': 0.5, 'aerial': 0.3, 'ground': 0.2}
                spawn_type = random.choices(list(obstacle_weights.keys()), weights=list(obstacle_weights.values()))[0]
                available_obstacles = [obs for obs in self.desert_sprites if obs['spawn_type'] == spawn_type]
            elif current_environment == 2 and self.snow_sprites:
                obstacle_weights = {'ground_deadly': 0.5, 'aerial': 0.3, 'ground': 0.2}
                spawn_type = random.choices(list(obstacle_weights.keys()), weights=list(obstacle_weights.values()))[0]
                available_obstacles = [obs for obs in self.snow_sprites if obs['spawn_type'] == spawn_type]
            elif current_environment == 3 and self.dongbei_sprites:
                obstacle_weights = {'ground_deadly': 0.5, 'aerial': 0.3, 'ground': 0.2}
                spawn_type = random.choices(list(obstacle_weights.keys()), weights=list(obstacle_weights.values()))[0]
                available_obstacles = [obs for obs in self.dongbei_sprites if obs['spawn_type'] == spawn_type]
            else:
                return
        
            # 生成障碍物
            if available_obstacles:
                obstacle_data = random.choice(available_obstacles)
                obstacle_x = SCREEN_WIDTH + 50
            
                if spawn_type == 'ground' or spawn_type == 'ground_deadly':
                    obstacle_y = ground_y - obstacle_data['sprite'].get_height()
                    obstacle = Obstacle(obstacle_x, obstacle_y, obstacle_data['sprite'], 
                                  obstacle_data['type'], obstacle_data['deadly'])
                    self.obstacles.append(obstacle)
            
                elif spawn_type == 'aerial':
                    platform_y = ground_y - 120 - obstacle_data['height']
                    platform = Platform(obstacle_x, platform_y, obstacle_data['sprite'])
                    self.platforms.append(platform)
                
                    # 在平台上生成金币
                    if random.random() < self.coin_spawn_chance:
                        self.spawn_coin_on_platform(platform)

    def spawn_coin_on_platform(self, platform):
        """在平台中间生成金币"""
        coin_x = platform.x + platform.width // 2 - 10
        coin_y = platform.y - 25
        coin = Coin(coin_x, coin_y)
        self.coins.append(coin)


    # 更新障碍物和平台
    def update(self, scroll_speed):
        for obstacle in self.obstacles[:]:
            obstacle.update(scroll_speed)
            if obstacle.is_off_screen():
                self.obstacles.remove(obstacle)
        
        for platform in self.platforms[:]:
            platform.update(scroll_speed)
            if platform.is_off_screen():
                self.platforms.remove(platform)

        for coin in self.coins[:]:
            coin.update(scroll_speed)
            if coin.is_off_screen() or coin.collected:
                self.coins.remove(coin)

    # 绘制障碍物和平台
    def draw(self, screen):
        for platform in self.platforms:
            platform.draw(screen)
        for obstacle in self.obstacles:
            obstacle.draw(screen)
        for coin in self.coins:
            coin.draw(screen)

    # 检测玩家与障碍物的碰撞
    def check_collision(self, player_rect):
        for obstacle in self.obstacles:
            if obstacle.deadly and player_rect.colliderect(obstacle.get_rect()): # 检测玩家与障碍物的碰撞
                return True
        return False
    
    # 检测玩家是否在平台上
    def is_player_on_platform(self,player_rect):
        for platform in self.platforms:
            platform_rect = platform.get_rect()
            player_bottom = player_rect.bottom
            player_top = player_rect.top
            if abs(player_bottom - platform_rect.top) <= 8:
                if (player_rect.right > platform_rect.left and player_rect.left<platform_rect.right):
                    return True
        return False 
    
    # 检查金币收集
    def check_coin_collection(self, player_rect):
        collected_coins = 0
        for coin in self.coins:
            if not coin.collected and player_rect.colliderect(coin.get_rect()):
                coin.collected = True
                collected_coins += 1
        return collected_coins
    
    def clear_obstacles(self):
        self.obstacles.clear()
        self.platforms.clear()
        self.coins.clear()  