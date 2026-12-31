import pygame
from matrix_functions import *

class Camera:
    def __init__(self, render, position):
        self.render = render
        self.position = np.array([*position, 1.0])
        self.forward = np.array([0, 0, 1, 1])
        self.up = np.array([0, 1, 0, 1])
        self.right = np.array([1, 0, 0, 1])

        self.hor_fov = math.pi / 3 #60 degrees
        self.ver_fov = self.hor_fov * (render.HEIGHT / render.WIDTH)
        self.near_plane = 0.1
        self.far_plane = 100

        self.move_speed = 0.02
        self.rotate_speed = 0.01

    #same controls as Maya
    def camera_controls(self):
        key = pygame.key.get_pressed()
        if key[pygame.K_a]:
            self.position -= self.right * self.move_speed
        if key[pygame.K_d]:
            self.position += self.right * self.move_speed
        if key[pygame.K_w]:
            self.position += self.forward * self.move_speed
        if key[pygame.K_s]:
            self.position -= self.forward * self.move_speed
        if key[pygame.K_q]:
            self.position += self.up * self.move_speed
        if key[pygame.K_e]:
            self.position -= self.up * self.move_speed

        if key[pygame.K_LEFT]:
            self.camera_yaw(-self.rotate_speed)
        if key[pygame.K_RIGHT]:
            self.camera_yaw(self.rotate_speed)
        if key[pygame.K_UP]:
            self.camera_pitch(-self.rotate_speed)
        if key[pygame.K_DOWN]:
            self.camera_pitch(self.rotate_speed)

    def camera_yaw(self, angle):
        rotate = rotate_y(angle)
        self.forward = self.forward @ rotate
        self.right = self.right @ rotate
        self.up = self.up @ rotate

    def camera_pitch(self, angle):
        rotate = rotate_x(angle)
        self.forward = self.forward @ rotate
        self.right = self.right @ rotate
        self.up = self.up @ rotate





    #to move the camera, the object moves in the opposite direction to give the effect
    def translate_matrix(self):
        x, y, z, w = self.position
        return np.array([
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [-x, -y, -z, 1]
        ])
    
    def rotate_matrix(self):
        rx, ry, rz, w = self.right
        fx, fy, fz, w = self.forward
        ux, uy, uz, w = self.up
        return np.array([
            [rx, ux, fx, 0],
            [ry, uy, fy, 0],
            [rz, uz, fz, 0],
            [0, 0, 0, 1]
        ])
    
    #in order to set the camera, first shift the window so the camera is at the origin, then rotate the camera
    #rotating the camera first will cause the world to rotate around the world origin and not the camera origin
    def camera_matrix(self):
        return self.translate_matrix() @ self.rotate_matrix()