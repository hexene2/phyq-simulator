import pygame
pygame.init()

window_y = 500
window_x = 500
gravity = 200
clock = pygame.time.Clock()
maxfps = 60
screen = pygame.display.set_mode((window_y, window_x))

x ,y = window_x/2 , 0
rect_x , rect_y = 100 , 100
running = 1
dt =0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    
    screen.fill((10 ,10 ,10))
    pygame.draw.rect(screen ,(250,250,250),pygame.Rect(x-(rect_x/2) , y-(rect_y/2), rect_x, rect_y))    
    dt += clock.tick(maxfps)/1000
    print(dt)
    y = (gravity*dt*dt)/2
    pygame.display.flip()
    clock.tick(maxfps)
