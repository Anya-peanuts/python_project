import pygame
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WHITE, RED, GREEN
from src.background import MultiEnvironmentBackground
from src.player import Player
from src.obstacles import ObstacleManager
from src.menu import MenuState

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("跑酷游戏")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # 游戏状态
        self.game_state = "MENU"  # MENU, PLAYING, GAME_OVER
        self.game_over = False
        self.score = 0
        
        # 初始化游戏组件
        self.background = None
        self.player = None
        self.obstacle_manager = None
        
        # 字体
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # 菜单
        self.menu = MenuState(self.screen, self.font, self.small_font)
        
        # 爱心图片
        try:
            self.heart_image = pygame.image.load("assets/images/heart.png")
            self.heart_image = pygame.transform.scale(self.heart_image, (30, 30))
        except pygame.error:
            self.heart_image = None

        pygame.mixer.init()
        self.music_loaded = False  # 添加这一行
        

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif self.game_state == "MENU":
                menu_result = self.menu.handle_events(event)
                if menu_result == "Start": 
                    self.game_state = "PLAYING"
                    self.init_game()
                elif menu_result == "Exit":
                    self.running = False
            
            elif self.game_state == "PLAYING":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.game_state = "MENU"
                    elif event.key == pygame.K_SPACE and not self.game_over:
                        self.player.jump()
                    elif event.key == pygame.K_a and not self.game_over:
                        self.player.move_left()
                    elif event.key == pygame.K_d and not self.game_over:
                        self.player.move_right()
                    elif event.key == pygame.K_r and self.game_over:
                        self.restart_game()
                elif event.type == pygame.KEYUP:
                    if (event.key == pygame.K_a or event.key == pygame.K_d) and not self.game_over:
                        self.player.stop_horizontal_movement()

    def init_game(self):
        """初始化游戏组件"""
        self.background = MultiEnvironmentBackground()
        self.player = Player(self.background.get_ground_y())
        self.obstacle_manager = ObstacleManager()
        self.score = 0
        self.game_over = False

    def update(self):
        if self.game_state == "MENU":
            self.menu.update()
        elif self.game_state == "PLAYING" and not self.game_over:
            # 原有的游戏更新逻辑
            self.background.update()
            self.player.update(self.background.get_ground_y(), self.obstacle_manager)
        
            # 只加载一次背景音乐
            if not self.music_loaded:
                try:
                    pygame.mixer.music.load("assets/sounds/background_music1.mp3")
                    pygame.mixer.music.set_volume(1.0)
                    pygame.mixer.music.play(-1)  # -1表示无限循环播放
                    self.music_loaded = True
                except pygame.error as e:
                    print(f"背景音乐加载失败: {e}")
                    self.music_loaded = True  # 防止重复尝试
        
            self.obstacle_manager.spawn_obstacle(
                self.background.current_environment,
                self.background.get_ground_y(),
                self.background.scroll_speed
            )
        
            self.obstacle_manager.update(self.background.scroll_speed)
        
            # 碰撞检测
            player_rect = self.player.get_collision_rect()
            if self.obstacle_manager.check_collision(player_rect):
                if self.player.take_damage():
                    pass
                if self.player.current_health <= 0:
                    self.game_over = True
        
            # 金币收集
            collected = self.obstacle_manager.check_coin_collection(player_rect)
            if collected > 0:
                self.player.coins_collected += collected
        
            self.score += 1


    def draw(self):
        if self.game_state == "MENU":
            self.menu.draw()
        elif self.game_state == "PLAYING":
            self.background.draw(self.screen)
            self.obstacle_manager.draw(self.screen)
            self.player.draw(self.screen)
            self.draw_ui()
        
        pygame.display.flip()

    def draw_ui(self):
        if not self.game_over:
            ui_surface = pygame.Surface((450, 200))
            ui_surface.set_alpha(180)
            ui_surface.fill((0, 0, 0))
            self.screen.blit(ui_surface, (10, 10))
            
            score_text = self.font.render(f"score: {self.score}", True, WHITE)
            self.screen.blit(score_text, (20, 20))
            # 血量显示
            health_text = self.small_font.render(f"health:{self.player.current_health}", True, WHITE)
            self.screen.blit(health_text, (20, 175))
            self.draw_hearts()
            # 显示金币数量
            coin_text = self.small_font.render(f"Coins: {self.player.coins_collected}", True, (255, 215, 0))
            self.screen.blit(coin_text, (20, 50))

            progress = self.background.transition_progress / self.background.transition_distance
            progress_width = int(300 * progress)
            pygame.draw.rect(self.screen, (100, 100, 100), (20, 75, 300, 20))
            pygame.draw.rect(self.screen, GREEN, (20, 75, progress_width, 20))
            progress_text = self.small_font.render(f"progress: {int(progress * 100)}%", True, WHITE)
            self.screen.blit(progress_text, (20, 100))
            
            
            
            
        else:
            game_over_surface = pygame.Surface((400, 200))
            game_over_surface.set_alpha(200)
            game_over_surface.fill((0, 0, 0))
            self.screen.blit(game_over_surface, (SCREEN_WIDTH//2 - 200, SCREEN_HEIGHT//2 - 100))
            
            game_over_text = self.font.render("game over!", True, RED)
            final_score_text = self.font.render(f"final score: {self.score}", True, WHITE)
            restart_text = self.small_font.render("press R to restart", True, WHITE)
            
            self.screen.blit(game_over_text, (SCREEN_WIDTH//2 - 80, SCREEN_HEIGHT//2 - 60))
            self.screen.blit(final_score_text, (SCREEN_WIDTH//2 - 90, SCREEN_HEIGHT//2 - 20))
            self.screen.blit(restart_text, (SCREEN_WIDTH//2 - 60, SCREEN_HEIGHT//2 + 20))

    def draw_hearts(self):
        heart_size = 30
        heart_spacing = 35  # 增加间距
        start_y = 20
        # 修正起始位置计算
        start_x = SCREEN_WIDTH - (self.player.max_health * heart_spacing) - 10
    
        for i in range(self.player.max_health):
            heart_x = start_x + (i * heart_spacing)
        
            if i < self.player.current_health:
                # 有血量的爱心
                self.screen.blit(self.heart_image, (heart_x, start_y))
            else:
                # 失去血量的爱心（灰色）
                gray_heart = self.heart_image.copy()
                gray_heart.fill((100, 100, 100), special_flags=pygame.BLEND_MULT)
                self.screen.blit(gray_heart, (heart_x, start_y))



    def restart_game(self):
        self.init_game()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()