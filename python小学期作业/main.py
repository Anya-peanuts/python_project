import sys
import pygame
from src.game import Game

def main():
    """游戏主入口函数"""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"游戏运行出错: {e}")
    finally:
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()


