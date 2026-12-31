import pygame
from matrix_functions import *

class Object3D:
    def __init__(self, render):
        self.render = render

        #write down the vertices as a numpy array, each represented in homogeneous coordinates
        #this allows the matrix functions to work 

        self.vertices = np.array([(0, 0, 0, 1), (0, 1, 0, 1), (1, 1, 0, 1), (1, 0, 0, 1),
                                  (0, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 1), (1, 0, 1, 1)])
        #the vertices are in order 0-7. Each face consists of the 4 vertices which make up the face.
        self.faces = np.array([(0, 1, 2, 3), (4, 5, 6, 7), (0, 4, 5, 1), (2, 3, 7, 6), (1, 2, 6, 5), (0, 3, 7, 4)])

        self.font = pygame.font.SysFont('Arial', 30, bold=True)
        self.color_faces = [(pygame.Color('orange'), face) for face in self.faces]
        self.movement_flag, self.draw_vertices = True, True
        self.label = ''

    def draw(self):
        self.screen_projection()
        self.movement()

    def movement(self):
        if self.movement_flag:
            self.rotate_y(pygame.time.get_ticks() % 0.005)

    #to project an image, we first need to map it to camera space, then map it to clip space.
    def screen_projection(self):
        #first, it positions the world
        vertices = self.vertices @ self.render.camera.camera_matrix()

        #then maps the frustum into a 2x2x2 box.
        vertices = vertices @ self.render.projection.projection_matrix

        #then, convert to normalized device coordinates so the object looks the same on all devices
        #anything outside of the 2x2x2 box will not be displayed on screen as it is cut off.
        w = vertices[:, -1]
        vertices = vertices / w.reshape(-1, 1)
        vertices[(vertices > 2) | (vertices < -2)] = 0

        #finally, convert the (-1, 1) coordinates to (0, window height/width) so it can be drawn
        vertices = vertices @ self.render.projection.to_screen_matrix

        #drop the z and dw columns, we only need x and y coordinates to draw
        vertices = vertices[:, :2]

        
        #finally, draw the object, starting with the faces and then the vertices
        for index, color_face in enumerate(self.color_faces):
            color, face = color_face
            polygon = vertices[face]
            if not np.any((polygon == self.render.H_WIDTH) | (polygon == self.render.H_HEIGHT)):
                pygame.draw.polygon(self.render.screen, color, polygon, 3)
                if self.label:
                    text = self.font.render(self.label[index], True, pygame.Color('white'))
                    self.render.screen.blit(text, polygon[-1])

        if self.draw_vertices:
            for vertex in vertices:
                if not np.any((vertex == self.render.H_WIDTH) | (vertex == self.render.H_HEIGHT)):
                    pygame.draw.circle(self.render.screen, pygame.Color('white'), vertex, 6)



    def translate(self, pos):
        self.vertices = self.vertices @ translate(pos)

    #applying the matrix functions by multiplying the function matrix with the object
    def scale(self, size):
        self.vertices = self.vertices @ scale(size)
    
    def rotate_x(self, angle):
        self.vertices = self.vertices @ rotate_x(angle)
    
    def rotate_y(self, angle):
        self.vertices = self.vertices @ rotate_y(angle)

    def rotate_z(self, angle):
        self.vertices = self.vertices @ rotate_z(angle)
        

#draw the axis
class Axes(Object3D):
    def __init__(self, render):
        super().__init__(render)
        self.vertices = np.array([(0, 0, 0, 1), (1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1)])
        self.faces = np.array([(0, 1), (0, 2), (0, 3)]) #the axis is 3 lines so we only need to connect two vertices
        self.colors = [pygame.Color('red'), pygame.Color('green'), pygame.Color('blue')]
        self.color_faces = [(color, face) for color, face in zip(self.colors, self.faces)]
        self.draw_vertices = False
        self.label = 'XYZ'


