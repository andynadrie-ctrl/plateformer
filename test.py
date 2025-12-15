import pygame
from sys import exit
pygame.init()

screen= pygame.display.set_mode((800,600))
pygame.display.set_caption("bosh")
clock= pygame.time.Clock()
test_font=pygame.font.Font(None,50)


sky_surface=pygame.image.load("Desktop/sky.JPG")
sky_surface=pygame.transform.scale(sky_surface,(800,600))#before putting the sizes of an image call it back and add a ",", after you set the sizes

ground_surface=pygame.image.load("Desktop/ground.JPG")
ground_surface=pygame.transform.scale(ground_surface,(800,200))

text_surface=test_font.render("Nadrie's Game",False,"Green")
text_rect=text_surface.get_rect(center=(400,50))


snail_surface=pygame.image.load("Desktop/gary.png")

snail_rect=snail_surface.get_rect(topleft=(200,275))

perso_surface=pygame.image.load("Desktop/perso.png").convert_alpha()
perso_rect=perso_surface.get_rect(midbottom=(500,460))


while True:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            pygame.quit(  )
            exit()
        if event.type==pygame.MOUSEMOTION:
            if perso_rect.collidepoint(event.pos): 
                   print("collision")

    screen.blit(sky_surface,(0,0))#to make objects move right increase x and  to move down increase y this is bcs the coordinates(0,0) are situated at the top left corner of the screen
    screen.blit(ground_surface,(0,400))
    screen.blit(text_surface,text_rect)

    screen.blit(snail_surface,snail_rect)
    
    snail_rect.left+=5
    if snail_rect.left>800:snail_rect.right=0

    #pygame.draw.line(screen,'Gold',(0,0),(800,300),10)

    #perso_rect.right-=1    
    screen.blit(perso_surface,perso_rect)
 
   # if perso_rect.colliderect(snail_rect):
   #     print("Collision")
   # else:
   #     print("no collision")



    pygame.display.update()
    clock.tick(60)
