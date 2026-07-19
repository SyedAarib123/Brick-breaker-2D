# import pygame
# pygame.init()
# WIDTH=700
# HEIGHT=600
# window=pygame.display.set_mode((WIDTH,HEIGHT))
# ball_x=300
# ball_y=200
# speed_x=20
# speed_y=20
# clock=pygame.time.Clock()
# run=True
# while run:
#     window.fill((255,0,0))
#     for event in pygame.event.get():
#         if event.type==pygame.QUIT:
#             run=False

#     if ball_x<0:
#         ball_x=0

#     if ball_y<0:
#         ball_y=0

#     if ball_x>WIDTH-30:
#         speed_x=-speed_x

#     if ball_y>HEIGHT-30:
#         speed_y=-speed_y

#     #        340  =  320+20
#     ball_x=ball_x+speed_x
#     ball_y=ball_y+speed_y

#     pygame.draw.circle(window,(0,0,255),(ball_x,ball_y),30)
#     pygame.display.update()
#     clock.tick(20)

# pygame.quit()
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# pygame.init()
# WIDTH=700
# HEIGHT=600
# RED=(255,0,0)
# GREEN=(0,255,0)
# BLUE=(0,0,255)
# WHITE=(255,255,255)
# PURPLE=(255,255,0)
# YELLOW=(0,255,255)
# radius=20

# window=pygame.display.set_mode((WIDTH,HEIGHT))

# balls=[
#     {"x":100,"y":100,"sx":5,"sy":7,"color":RED},
#     {"x":200,"y":200,"sx":8,"sy":10,"color":YELLOW},
#     {"x":300,"y":100,"sx":8,"sy":5,"color":WHITE},
#     {"x":200,"y":300,"sx":10,"sy":7,"color":PURPLE},
#     {"x":400,"y":320,"sx":6,"sy":9,"color":GREEN}
# ]

# clock=pygame.time.Clock()
# run=True
# while run:
#     window.fill(BLUE)
#     for event in pygame.event.get():
#         if event.type==pygame.QUIT:
#             run=False

#     for ball in balls:
#         ball["x"]=ball["x"]+ball["sx"]
#         ball["y"]=ball["y"]+ball["sy"]

#         if ball["x"]<radius or ball["x"]>WIDTH-radius:
#             ball["sx"]=-ball["sx"]
#         if ball["y"]<radius or ball["y"]>HEIGHT-radius:
#             ball["sy"]=-ball["sy"]

#         pygame.draw.circle(window,ball["color"],(ball["x"],ball["y"]),radius)      

#     pygame.display.update()
#     clock.tick(20)


# pygame.quit()
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# pygame.init()
# # window variables
# WIDTH=800
# HEIGHT=600
# window=pygame.display.set_mode((WIDTH,HEIGHT))
# pygame.display.set_caption("Pong game")
# # ball variables
# ball_x=300
# ball_y=200
# speed_x=20
# speed_y=20
# radius=10

# # paddle variables
# paddle_left_x=10
# paddle_left_y=250
# paddle_width=10
# paddle_height=100
# paddle_speed=10
# paddle_right_x=780
# paddle_right_y=250

# # paddle movement variables
# left_paddle_change=0
# right_paddle_change=0
# clock=pygame.time.Clock()
# run=True
# while run:
#     window.fill((0,0,0))
#     for event in pygame.event.get():
#         if event.type==pygame.QUIT:
#             run=False

#         if event.type==pygame.KEYDOWN:
#             if event.key==pygame.K_w:
#                 left_paddle_change=-paddle_speed
#             if event.key==pygame.K_s:
#                 left_paddle_change=paddle_speed 
#             if event.key==pygame.K_UP:
#                 right_paddle_change=-paddle_speed 
#             if event.key==pygame.K_DOWN:
#                 right_paddle_change=paddle_speed      
#         #Keyup
#         if event.type==pygame.KEYUP:
#             if event.key==pygame.K_w or event.key==pygame.K_s:
#                 left_paddle_change=0

#             if event.key==pygame.K_UP or event.key==pygame.K_DOWN:
#                 right_paddle_change=0

    
#     ball_x=ball_x+speed_x
#     ball_y=ball_y+speed_y

#     if ball_x<radius or ball_x >WIDTH-radius:
#         speed_x=-speed_x
#     if ball_y<radius or ball_y>HEIGHT-radius:
#         speed_y=-speed_y  

#     paddle_left_y=paddle_left_y+left_paddle_change
#     paddle_right_y=paddle_right_y+right_paddle_change
    

#     if paddle_left_y<0:
#         paddle_left_y=0
#     if paddle_right_y<0:
#         paddle_right_y=0   
#     if paddle_left_y>HEIGHT-paddle_height:
#         paddle_left_y=HEIGHT-paddle_height     
#     if paddle_right_y>HEIGHT-paddle_height:
#         paddle_right_y=HEIGHT-paddle_height

#     #left paddle collision
#     if ball_x-radius<=paddle_left_x+paddle_width:
#         if  paddle_left_y <ball_y <paddle_left_y+paddle_height :
#             speed_x=-speed_x   
#     #right paddle collision        
#     if ball_x>=paddle_right_x-radius:
#         if  paddle_right_y <ball_y <paddle_right_y+paddle_height :
#             speed_x=-speed_x
#     pygame.draw.circle(window,(255,255,255),(ball_x,ball_y),radius)        
#     pygame.draw.rect(window,(255,255,255),(paddle_left_x,paddle_left_y,paddle_width,paddle_height))
#     pygame.draw.rect(window,(255,255,255),(paddle_right_x,paddle_right_y,paddle_width,paddle_height))
#     pygame.display.update()
#     clock.tick(15)
    
    
# pygame.quit()
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# pygame.init()

# # window variables
# WIDTH = 800
# HEIGHT = 600
# window = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Pong Game")

# # ball variables
# ball_x = 300
# ball_y = 200
# speed_x = 5
# speed_y = 5
# radius = 10

# # paddle variables
# paddle_left_x = 10
# paddle_left_y = 250
# paddle_width = 10
# paddle_height = 100
# paddle_speed = 10

# paddle_right_x = 780
# paddle_right_y = 250

# # paddle movement
# left_paddle_change = 0
# right_paddle_change = 0

# clock = pygame.time.Clock()
# run = True

# while run:

#     window.fill((0, 0, 0))

#     for event in pygame.event.get():

#         if event.type == pygame.QUIT:
#             run = False

#         if event.type == pygame.KEYDOWN:

#             if event.key == pygame.K_w:
#                 left_paddle_change = -paddle_speed
#             if event.key == pygame.K_s:
#                 left_paddle_change = paddle_speed

#             if event.key == pygame.K_UP:
#                 right_paddle_change = -paddle_speed
#             if event.key == pygame.K_DOWN:
#                 right_paddle_change = paddle_speed

#         if event.type == pygame.KEYUP:

#             if event.key == pygame.K_w or event.key == pygame.K_s:
#                 left_paddle_change = 0

#             if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
#                 right_paddle_change = 0

#     # ball movement
#     ball_x += speed_x
#     ball_y += speed_y

#     # wall collision
#     if ball_x < radius or ball_x > WIDTH - radius:
#         speed_x = -speed_x

#     if ball_y < radius or ball_y > HEIGHT - radius:
#         speed_y = -speed_y

#     # paddle movement
#     paddle_left_y += left_paddle_change
#     paddle_right_y += right_paddle_change

#     # keep paddles inside screen
#     if paddle_left_y < 0:
#         paddle_left_y = 0
#     if paddle_left_y > HEIGHT - paddle_height:
#         paddle_left_y = HEIGHT - paddle_height

#     if paddle_right_y < 0:
#         paddle_right_y = 0
#     if paddle_right_y > HEIGHT - paddle_height:
#         paddle_right_y = HEIGHT - paddle_height

#     # left paddle collision
#     if ball_x - radius <= paddle_left_x + paddle_width:
#         if paddle_left_y < ball_y < paddle_left_y + paddle_height:
#             speed_x = -speed_x

#     # right paddle collision
#     if ball_x + radius >= paddle_right_x:
#         if paddle_right_y < ball_y < paddle_right_y + paddle_height:
#             speed_x = -speed_x

#     # draw objects
#     pygame.draw.circle(window, (255, 255, 255), (ball_x, ball_y), radius)

#     pygame.draw.rect(window, (255, 255, 255),
#                      (paddle_left_x, paddle_left_y, paddle_width, paddle_height))

#     pygame.draw.rect(window, (255, 255, 255),
#                      (paddle_right_x, paddle_right_y, paddle_width, paddle_height))

#     pygame.display.update()
#     clock.tick(60)

# pygame.quit()
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# pygame.init()

# # window variables
# WIDTH = 800
# HEIGHT = 600
# window = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Pong Game")

# # ball variables
# ball_x = 300
# ball_y = 200
# speed_x = 10
# speed_y = 10
# radius = 10

# # paddle variables
# paddle_left_x = 10
# paddle_left_y = 250
# paddle_width = 10
# paddle_height = 100
# paddle_speed = 10

# paddle_right_x = 780
# paddle_right_y = 250

# # paddle movement variables
# left_paddle_change = 0
# right_paddle_change = 0

# clock = pygame.time.Clock()
# run = True

# while run:

#     window.fill((0, 0, 0))

#     for event in pygame.event.get():

#         if event.type == pygame.QUIT:
#             run = False

#         # keydown
#         if event.type == pygame.KEYDOWN:

#             if event.key == pygame.K_w:
#                 left_paddle_change = -paddle_speed

#             if event.key == pygame.K_s:
#                 left_paddle_change = paddle_speed

#             if event.key == pygame.K_UP:
#                 right_paddle_change = -paddle_speed

#             if event.key == pygame.K_DOWN:
#                 right_paddle_change = paddle_speed

#         # keyup
#         if event.type == pygame.KEYUP:

#             if event.key == pygame.K_w or event.key == pygame.K_s:
#                 left_paddle_change = 0

#             if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
#                 right_paddle_change = 0

#     # ball movement
#     ball_x += speed_x
#     ball_y += speed_y

#     # wall collision
#     if ball_x < radius or ball_x > WIDTH - radius:
#         speed_x = -speed_x

#     if ball_y < radius or ball_y > HEIGHT - radius:
#         speed_y = -speed_y

#     # paddle movement
#     paddle_left_y += left_paddle_change
#     paddle_right_y += right_paddle_change

#     # keep paddles inside screen
#     if paddle_left_y < 0:
#         paddle_left_y = 0

#     if paddle_left_y > HEIGHT - paddle_height:
#         paddle_left_y = HEIGHT - paddle_height

#     if paddle_right_y < 0:
#         paddle_right_y = 0

#     if paddle_right_y > HEIGHT - paddle_height:
#         paddle_right_y = HEIGHT - paddle_height

#     # left paddle collision
#     if ball_x - radius <= paddle_left_x + paddle_width:
#         if paddle_left_y < ball_y < paddle_left_y + paddle_height:
#             speed_x = -speed_x
#             ball_x = paddle_left_x + paddle_width + radius

#     # right paddle collision
#     if ball_x + radius >= paddle_right_x:
#         if paddle_right_y < ball_y < paddle_right_y + paddle_height:
#             speed_x = -speed_x
#             ball_x = paddle_right_x - radius

#     # draw objects
#     pygame.draw.circle(window, (255, 255, 255), (ball_x, ball_y), radius)

#     pygame.draw.rect(window, (255, 255, 255),
#                      (paddle_left_x, paddle_left_y, paddle_width, paddle_height))

#     pygame.draw.rect(window, (255, 255, 255),
#                      (paddle_right_x, paddle_right_y, paddle_width, paddle_height))

#     pygame.display.update()
#     clock.tick(30)

# pygame.quit() 
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# pygame.init()

# # window variables
# WIDTH = 800
# HEIGHT = 600
# window = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Pong Game")

# # ball variables
# ball_x = 300
# ball_y = 200
# speed_x = 10
# speed_y = 10
# radius = 10

# # paddle variables
# paddle_left_x = 10
# paddle_left_y = 250
# paddle_width = 10
# paddle_height = 100
# paddle_speed = 10

# paddle_right_x = 780
# paddle_right_y = 250

# # paddle movement variables
# left_paddle_change = 0
# right_paddle_change = 0

# # score variables
# left_score = 0
# right_score = 0

# font = pygame.font.Font(None, 50)

# clock = pygame.time.Clock()
# run = True

# while run:

#     window.fill((0, 0, 0))

#     for event in pygame.event.get():

#         if event.type == pygame.QUIT:
#             run = False

#         # keydown
#         if event.type == pygame.KEYDOWN:

#             if event.key == pygame.K_w:
#                 left_paddle_change = -paddle_speed

#             if event.key == pygame.K_s:
#                 left_paddle_change = paddle_speed

#             if event.key == pygame.K_UP:
#                 right_paddle_change = -paddle_speed

#             if event.key == pygame.K_DOWN:
#                 right_paddle_change = paddle_speed

#         # keyup
#         if event.type == pygame.KEYUP:

#             if event.key == pygame.K_w or event.key == pygame.K_s:
#                 left_paddle_change = 0

#             if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
#                 right_paddle_change = 0

#     # ball movement
#     ball_x += speed_x
#     ball_y += speed_y

#     # top & bottom wall collision
#     if ball_y < radius or ball_y > HEIGHT - radius:
#         speed_y = -speed_y

#     # scoring system
#     if ball_x < 0:
#         right_score += 1
#         ball_x = WIDTH // 2
#         ball_y = HEIGHT // 2

#     if ball_x > WIDTH:
#         left_score += 1
#         ball_x = WIDTH // 2
#         ball_y = HEIGHT // 2

#     # paddle movement
#     paddle_left_y += left_paddle_change
#     paddle_right_y += right_paddle_change

#     # keep paddles inside screen
#     if paddle_left_y < 0:
#         paddle_left_y = 0

#     if paddle_left_y > HEIGHT - paddle_height:
#         paddle_left_y = HEIGHT - paddle_height

#     if paddle_right_y < 0:
#         paddle_right_y = 0

#     if paddle_right_y > HEIGHT - paddle_height:
#         paddle_right_y = HEIGHT - paddle_height

#     # left paddle collision
#     if ball_x - radius <= paddle_left_x + paddle_width:
#         if paddle_left_y < ball_y < paddle_left_y + paddle_height:
#             speed_x = -speed_x
#             ball_x = paddle_left_x + paddle_width + radius

#     # right paddle collision
#     if ball_x + radius >= paddle_right_x:
#         if paddle_right_y < ball_y < paddle_right_y + paddle_height:
#             speed_x = -speed_x
#             ball_x = paddle_right_x - radius

#     # draw ball
#     pygame.draw.circle(window, (255, 255, 255), (ball_x, ball_y), radius)

#     # draw paddles
#     pygame.draw.rect(window, (255, 255, 255),
#                      (paddle_left_x, paddle_left_y, paddle_width, paddle_height))

#     pygame.draw.rect(window, (255, 255, 255),
#                      (paddle_right_x, paddle_right_y, paddle_width, paddle_height))
#     # display score

#     left_text = font.render(f"left score: {left_score}", True, (255,255,255))
#     right_text = font.render(f"right score:{right_score}", True, (255,255,255))

#     window.blit(left_text,(100,20))
#     window.blit(right_text,(470,20))

#     pygame.display.update()
#     clock.tick(30)

# pygame.quit()
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# import random
# pygame.init()
# # window variables
# WIDTH = 800
# HEIGHT = 600
# window = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Catch the falling ball!")

# # ball variables
# ball_radius = 10
# ball_x = random.randint(ball_radius,WIDTH-ball_radius)
# ball_y = 0
# ball_speed = 10
# # score variables
# score = 0

# # basket variables
# basket_x = 400
# basket_y = 570
# basket_WIDTH=150
# basket_HEIGHT=15
# basket_change = 0
# basket_speed = 10


# font = pygame.font.Font(None, 50)
# Clock = pygame.time.Clock()
# run=True

# while run:


#     window.fill((0, 0, 0))

#     for event in pygame.event.get():

#         if event.type == pygame.QUIT:
#             run = False

# # keydown
#         if event.type == pygame.KEYDOWN:

#             if event.key == pygame.K_LEFT:
#                 basket_change = - basket_speed

#             if event.key == pygame.K_RIGHT:
#                 basket_change = basket_speed
# # keyup
#         if event.type == pygame.KEYUP:

#             if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
#                 basket_change = 0

#     basket_x = basket_x + basket_change

# # Keep basket inside
#     if basket_x < 0:
#         basket_x = 0

#     ball_y = ball_y+ball_speed 

#     if basket_x > WIDTH - basket_WIDTH:
#         basket_x = WIDTH - basket_WIDTH
# # if ball touch basket
#     if ball_y+ball_radius>=basket_y:
#         if basket_x<= ball_x<=basket_x+basket_WIDTH:
#             score += 1
#             if score%10==0:
#                ball_speed+=1
#                basket_speed+=1
#                print(ball_speed)
#             ball_y = 0
#             ball_x = random.randint(ball_radius,WIDTH-ball_radius)
# # if ball touch bottem
#     if ball_y > HEIGHT:
#         ball_y = 0
#         ball_x = random.randint(ball_radius,WIDTH-ball_radius)

# #    basket_x = basket_x + basket_change
#     pygame.draw.circle(window,(255,255,255),(ball_x,ball_y),ball_radius)
#     pygame.draw.rect(window,(255,255,255),(basket_x,basket_y,basket_WIDTH,basket_HEIGHT))
#     text = font.render(f"score: {score}", True, (255,255,255))
#     window.blit(text,(50,20))
#     pygame.display.update()
#     Clock.tick(30)


# pygame.quit()
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# import random
# pygame.init()

# # window variables
# WIDTH = 800
# HEIGHT = 600
# window = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("pop the ballon")

# # balloon variables
# balloon_x = random.randint(0,WIDTH)
# balloon_y = random.randint(0,HEIGHT)
# ball_radius = 30

# # score variables
# score = 0
# font=pygame.font.SysFont("Arial",50)
# run = True

# while run:

#     window.fill((0, 0, 0))
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             run = False

#     # Mouse click        
#     if event.type == pygame.MOUSEBUTTONDOWN:
#         mouse_x,mouse_y=pygame.mouse.get_pos()
#         distance=((mouse_x-balloon_x)**2+(mouse_y-balloon_y)**2)**0.5
#         if distance<=ball_radius:
#             balloon_x = random.randint(0,WIDTH)
#             balloon_y = random.randint(0,HEIGHT)

#     pygame.draw.circle(window,(255,255,255),(balloon_x,balloon_y),ball_radius)

#     text = font.render(f"score: {score}", True, (255,255,255))
#     window.blit(text,(50,20))

#     pygame.display.update()
# pygame.quit()
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import pygame
# import random
# import time
# pygame.init()

# # window variables
# WIDTH = 800
# HEIGHT = 600
# window = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("pop the ballon 2")

# # balloon variables
# ball_radius = 30
# balloon_x = random.randint(ball_radius,WIDTH-ball_radius)
# balloon_y = HEIGHT-20
# balloon_speed = 3


# # score variables
# score = 0
# font=pygame.font.SysFont(None,50)
# clock = pygame.time.Clock()
# run = True
# while run:

#     window.fill((0, 0, 0))
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             run = False

# # Mouse click        
#     if event.type == pygame.MOUSEBUTTONDOWN:
#         mouse_x,mouse_y=pygame.mouse.get_pos()
#         distance=((mouse_x-balloon_x)**2+(mouse_y-balloon_y)**2)**0.5
#         if distance<=ball_radius:
#             score = score + 1
#             balloon_x = random.randint(ball_radius,WIDTH)
#             balloon_y = random.randint(ball_radius,HEIGHT)
#             if score%10==0:
#                balloon_speed+=1*2
#                print(balloon_speed)

#             if score==50:
#                 won_text = font.render("Congratulations! you won the game!, Score =" + str(score),True, (255,255,255))
#                 window.blit(won_text,(15,250))
#                 pygame.display.update()
#                 time.sleep(5)
#                 run = False

# # balloon movement 
#     balloon_y=balloon_y-balloon_speed
#     if balloon_y<=0:
#         balloon_x = random.randint(0, WIDTH)
#         balloon_y = HEIGHT-20

#     pygame.draw.circle(window,(255,255,255),(balloon_x,balloon_y),ball_radius)

#     text = font.render(f"score: {score}", True, (255,255,255))
#     window.blit(text,(50,20))

#     pygame.display.update()
#     clock.tick(60)
# pygame.quit()
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
import pygame
import time
pygame.init()

# window variables
WIDTH = 800
HEIGHT = 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker")

# paddle variables
paddle=pygame.Rect(400,550,100,30)
paddle_change = 0
paddle_speed=10

# ball variables
ball = pygame.Rect(390,300,20,20)
speed_x = 5
speed_y = -5

# bricks variables
bricks=[]
for row in range(5):
    for col in range(10):
        brick=pygame.Rect(col*80+5,row*30+5,70,20)
        bricks.append(brick)

font=pygame.font.SysFont(None,50)
clock = pygame.time.Clock()
run = True
while run:
    clock.tick(20)
    window.fill((0, 0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

# paddle movement
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                paddle_change=-paddle_speed
            if event.key==pygame.K_RIGHT:
                paddle_change=paddle_speed

        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT:
                paddle_change=0
            if event.key==pygame.K_RIGHT:
                paddle_change=0

    paddle.x=paddle.x+paddle_change

# keep paddles inside screen
    if paddle.left < 0:
        paddle.left = 0
    if paddle.right > WIDTH:
        paddle.right = WIDTH

# Move ball
    ball.x =ball.x+ speed_x
    ball.y =ball.y+ speed_y

# wall collsion 
    if ball.left <= 0 or ball.right >= WIDTH:
        speed_x *= -1

    if ball.top <= 0:
        speed_y *= - 1

# paddle collision
    if ball.colliderect(paddle):
        speed_y *= -1

# brick collision
    for brick in bricks[:]:
        if ball.colliderect(brick):
            bricks.remove(brick)
            speed_y *= -1
            break

# game over
    if ball.bottom >= HEIGHT:
        text = font.render("Game Over!!!",True,(255,255,255))
        window.blit(text,(20,550))
        time.sleep(3)
        pygame.display.update()
        run = False

    pygame.draw.ellipse(window, (255,255,255), ball)
    pygame.draw.rect(window,(255,255,255),paddle)
    for brick in bricks:
        pygame.draw.rect(window, (255,0,0), brick)

    pygame.display.update()
pygame.quit()