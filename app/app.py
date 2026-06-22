import pygame
pygame.init()

window_x = 700
window_y = 300
gravity = 200
clock = pygame.time.Clock()
maxfps = 60
screen = pygame.display.set_mode((window_x, window_y))

x ,y = window_x/2 , 0
rect_x , rect_y = 100 , 100
running = 1
dt =0

# functions

scale = 50
def lengthToPixal(i):
    x = i(1)
    if x == "km":return ((i(0) /1000)*scale)
    if x == "m":return ((i(0))*scale)
    if x == "cm":return ((i(0)*100)*scale)
    if x == "mm":return ((i(0)*1000)*scale)

def drawCoOrdinates():
    i = 0
    totali = int(window_x/scale)
    print(i , totali)
    while ((i*scale) < window_x):
        if i == totali/2:
            pygame.draw.line(screen ,(255,0,0), (scale*i , 0), (scale*i ,window_y), width=5)
        else:
            pygame.draw.line(screen ,(255,0,255), (scale*i , 0), (scale*i ,window_y))
        i +=1

    i = 0
    totali = int(window_y/scale)
    print(i , totali)
    while ((i*scale) < window_y):
        if i == totali/2:
            pygame.draw.line(screen ,(255,0,0), (0, scale*i), (window_x ,scale*i), width=5)
        else:
            pygame.draw.line(screen ,(255,0,255), (0, scale*i), (window_x ,scale*i))
        i +=1

# main loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.MOUSEWHEEL:
            print(event.precise_y)
            scale += event.precise_y
    
    screen.fill((10 ,10 ,10))
    drawCoOrdinates()
    pygame.display.flip()
    clock.tick(maxfps)
