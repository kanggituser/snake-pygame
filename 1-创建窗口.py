import sys
import pygame
W,H =  (600,480)    #窗口宽高
BGCOLOR = (227, 227, 227)  # 背景色
BLACK = (0, 0, 0)  # 网格线颜色
LINE_WIDTH = 1  # 网格线宽度
SIZE = 20  # 小方格大小


def main():
    # pygame初始化
    pygame.init()
    screen = pygame.display.set_mode((W,H))
    pygame.display.set_caption('贪吃蛇')

    # 创建计时器（防止while循环过快，占用太多CPU的问题）
    clock = pygame.time.Clock()

    while True:
        # 事件检测（例如键盘、鼠标等）
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        # 填充背景色
        screen.fill(BGCOLOR)

        # 画网格线（竖线）
        for x in range(SIZE, W, SIZE):
            pygame.draw.line(screen, BLACK, (x, 2 * SIZE), (x, H), LINE_WIDTH)
        # 画网格线（横线）
        for y in range(2 * SIZE, H, SIZE):
            pygame.draw.line(screen, BLACK, (0, y), (W, y), LINE_WIDTH)



        pygame.display.update()
        clock.tick(60)


if __name__ == '__main__':
    main()
