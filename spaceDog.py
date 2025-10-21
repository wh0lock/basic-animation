# spaceDog.py
# it's a dog in space!
# moves a dog across the screen
# Emily Adams, 10/21/25

def main():
    import pygame
    pygame.init()

    screen = pygame.display.set_mode((640, 480))
    pygame.display.set_caption("it's a dog in space!")

    background = pygame.Surface(screen.get_size())
    background = pygame.image.load('back.png')
    background = background.convert_alpha()

    image = pygame.image.load('Shepherd_default.png') 
    image = image.convert_alpha()
    image = pygame.transform.scale(image, (110,100))

    image_x = 320
    image_y = 200

    clock = pygame.time.Clock()
    keepGoing = True
    while keepGoing:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                keepGoing = False
        image_x += 3
        image_y += 3
        if image_x > screen.get_width():
            image_x = 0
        if image_y > screen.get_height():
            image_y = 0
        
        screen.blit(background, (0,0))
        screen.blit(image, (image_x, image_y))
        pygame.display.flip()
    pygame.quit()

if __name__ == "__main__":
    main()