from object3d import *
from camera import *
from projection import *
import pygame

class SoftwareRender:
    def __init__(self):
        pygame.init()
        self.WIDTH, self.HEIGHT = 1600, 900
        self.H_WIDTH, self.H_HEIGHT = self.WIDTH // 2, self.HEIGHT // 2
        self.FPS = 60
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.create_objects()

    def create_objects(self):
        self.camera = Camera(self, [0.5, 1, -4])
        self.projection = Projection(self)
        self.object = Object3D(self)
        self.object.translate([0.2, 0.4, 0.2])
        self.object.rotate_y(math.pi / 6)

        #draw the axes
        self.axes = Axes(self)
        self.axes.translate([0.7, 0.7, 0.7])
        self.world_axes = Axes(self)
        self.world_axes.movement_flag = False #the cube axes moves with it, the world axes stays put
        self.world_axes.scale(2.5)
        self.world_axes.translate([0.0001, 0.0001, 0.0001]) #so that it doesnt get hidden if its 0



    def draw(self):
        self.screen.fill(pygame.Color('darkslategray'))
        self.world_axes.draw()
        self.axes.draw()
        self.object.draw()

    def run(self):
        while self.running:
            self.draw()
            self.camera.camera_controls()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            #show the constant fps at the top of the window to track performance
            pygame.display.set_caption(str(self.clock.get_fps()))
            pygame.display.flip()
            self.clock.tick(self.FPS)

    
if __name__ == '__main__':
    window = SoftwareRender()
    window.run()