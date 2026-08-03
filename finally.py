import random
import sys
import pygame
import time

import os

#路径兼容函数
def get_resource(relative_path):
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

W,H =  (600,480)    #窗口宽高
BGCOLOR = (227, 227, 227)  # 背景色
BLACK = (0, 0, 0)  # 网格线颜色
LINE_WIDTH = 1  # 网格线宽度
SIZE = 20  # 小方格大小
RED = (255, 99, 99)  # 红色

def get_speed(score):
    """
    根据分数得到速度
    """
    speed_level = [(1, 0.4, 0, 50), (2, 0.3, 51, 150), (3, 0.2, 151, 250), (4, 0.1, 251, None)]
    for speed_info, speed, score_start, score_stop in speed_level:
        if score_stop and score_start <= score <= score_stop:
            return speed_info, speed
        elif score_stop is None and score >= score_start:
            return speed_info, speed

def create_snake():
    """
    创建蛇
    """
    snake = list()
    snake.append((2, 2))
    snake.append((1, 2))
    snake.append((0, 2))
    return snake

def get_food_style():
    # 随机得到一个颜色，同时不同颜色不同分数
    return random.choice([(10, (255, 100, 100)), (20, (100, 255, 100)), (30, (100, 100, 255))])

def create_random_food(snake):
    """
    随机创建食物
    """
    # 计算出所有方格
    all_position = [(x, y) for x in range(W // SIZE) for y in range(2, H // SIZE)]
    # 计算出可用方格（除了蛇之外的方格）
    temp_position = set(all_position) - set(snake)
    # 从可用方格中随机出一个位置
    return random.choice(list(temp_position))

def main():
    # pygame初始化
    pygame.init()
    # 创建计时器（防止while循环过快，占用太多CPU的问题）
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((W,H))
    pygame.display.set_caption('贪吃蛇')

    #分数、速度的字体
    font = pygame.font.Font(get_resource("simkai.ttf"),24)
    # game over 字体
    game_over_font = pygame.font.Font(get_resource("simkai.ttf"), 72)
    game_over_font_w, game_over_font_h = game_over_font.size('GAME OVER')
    # 再来一局
    game_again_font_w, game_again_font_h = font.size('鼠标点击任意位置，再来一局')
    # 左上角创建蛇
    snake = create_snake()
    # 随机创建食物
    food = create_random_food(snake)
    # 奖励的得分，随机食物的颜色
    reward_score, food_style = get_food_style()
    # 得分
    score = 0
    # 蛇移动的方向
    pos = (1, 0)
    # 蛇移动的速度
    speed_level, speed = get_speed(score)
    last_time = time.time()
    # 游戏结束标记
    game_over = False
   
    while True:
        # 事件检测（例如键盘、鼠标等）
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            #控制移动方向
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_w, pygame.K_UP):
                    pos = (0, -1)
                elif event.key in (pygame.K_s, pygame.K_DOWN):
                    pos = (0, 1)
                elif event.key in (pygame.K_a, pygame.K_LEFT):
                    pos = (-1, 0)
                elif event.key in (pygame.K_d, pygame.K_RIGHT):
                    pos = (1, 0)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button:
                if game_over:
                    # 蛇
                    snake = create_snake()
                    # 食物
                    food = create_random_food(snake)
                    reward_score, food_style = get_food_style()
                    # 方向
                    pos = (1, 0)
                    # 分数
                    score = 0
                    # 速度
                    speed_level, speed = get_speed(score)
                    # 重置游戏结束标记
                    game_over = False

        # 判断时间是否满足，然后移动蛇的位置
        if not game_over and time.time() - last_time > speed:
            last_time = time.time()
            #移动蛇的位置
            next_position = (snake[0][0] + pos[0], snake[0][1] + pos[1])

            # 判断要移动的位置是否是"食物"的位置
            if next_position == food:
                snake.insert(0, next_position)  # 将新位置添加到列表的头
                score += reward_score  # 吃到食物后，奖励分数
                speed_level, speed = get_speed(score)  # 重新计算速度

                # 创建一个新的食物
                food = create_random_food(snake)
                reward_score, food_style = get_food_style()
            else:
                if  0 <= next_position[0] <= W // SIZE - 1 and \
                    2 <= next_position[1] <= H // SIZE - 1 and \
                    next_position not in snake:
                    snake.insert(0, next_position)  # 将新位置添加到列表的头
                    snake.pop()  # 移除原列表最后一个元素的位置
                else:
                    # 游戏结束
                    game_over = True

        # 填充背景色
        screen.fill(BGCOLOR)

        # 画网格线（竖线）
        for x in range(SIZE, W, SIZE):
            pygame.draw.line(screen, BLACK, (x, 2 * SIZE), (x, H), LINE_WIDTH)
        # 画网格线（横线）
        for y in range(2 * SIZE, H, SIZE):
            pygame.draw.line(screen, BLACK, (0, y), (W, y), LINE_WIDTH)

        # 画蛇
        for s in snake:
            pygame.draw.rect(screen, RED, 
            (s[0] * SIZE + LINE_WIDTH,
            s[1] * SIZE + LINE_WIDTH,
            SIZE - LINE_WIDTH * 2,
            SIZE - LINE_WIDTH * 2),0)

        # 画食物
        pygame.draw.rect(screen, food_style, (food[0] * SIZE, food[1] * SIZE, SIZE, SIZE), 0)

        # 显示速度、分数
        speed_info = font.render('速度: %d' % speed_level, True, (0, 0, 0))
        screen.blit(speed_info, (30, 7))
        score_info = font.render('得分: %d' % score, True, (0, 0, 0))
        screen.blit(score_info, (450, 7))

        # 显示游戏结束画面
        if game_over:
            game_over_tips = game_over_font.render('GAME OVER', True, RED)
            screen.blit(game_over_tips, ((W - game_over_font_w) // 2, (H - game_over_font_h) // 2))
            # 显示"鼠标点击任意位置，再来一局"
            game_again = font.render('鼠标点击任意位置，再来一局', True, RED)
            screen.blit(game_again, ((W - game_again_font_w) // 2, (H - game_again_font_h) // 2 + 80))

        pygame.display.update()
        clock.tick(66) 

if __name__ == '__main__':
    main()
