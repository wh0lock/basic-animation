# basic animation
A program utilizing Pygame to animate something moving across the screen. Only runs with Pygame installed.

```
create function "main":
    - no parameters
    I - import and initialize
    import pygame <-- importing the pygame module
    pygame.init() <-- initializing the pygame module    

    D - Display configuration
    var "screen" gets pygame.display.set_mode((640, 480)) <-- small square for optimal framerate
    create caption with "pygame.display.set_caption("it's a dog in space!")" function

    E - Entities 
    var "background" gets "pygame.Surface(screen.get_size())" <-- gets size just in case size changes later
    var "background" gets "pygame.image.load('back.png')" <-- image found on opengameart.org: "Space background" by Westbeam
    var "background" gets "background.convert_alpha()" 

    image = pygame.image.load('Shepherd_default.png') <-- image found on opengameart.org: "German Shepherd" by Shephardskin
    image = image.convert_alpha
    image = pygame.transform.scale(image, (100, 100))

    image_x = 320
    image_y = 200

    A - Action 
        A - Assign values to key variables
        var "clock" gets "pygame.time.Clock()"
        keepGoing = True

        L - main loop
        while keepGoing:

        T - frame rate timer
            clock.tick(30) <-- sets to 30FPS maximum for consistency

        E - Event handling
            for event in pygame.event.get():
                if event.type gets pygame.QUIT, keepGoing gets False <-- ends loop
            image_x += 3
            image_y += 3
            if image_x > screen.get_width():
                image_x = 0
            if image_y > screen.get_height():
                image_y = 0

        R - refresh
            screen.blit(background, (0,0))
            screen.blit(image, (image_x, image_y))
            pygame.display.flip()

        pygame.quit()

    if __name__ == "__main__":
        call main
```
