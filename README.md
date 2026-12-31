**3D Engine from Scratch in Python**

I've been self studying Linear Algebra (a course I have to take next semester) and wanted to try an applied project using what I learned. Also wanted to learn more about NumPy and freshen up on my PyGame skills.

Project Level: Beginner/Intermediate

Description: This project is a lightweight Python software renderer that demonstrates 3D to 2D graphics pipeline—world/camera transforms, perspective divide, Normalized Display Coordinates to screen mapping, and Pygame wireframe rendering. It displays a simple cube and allows the user to move around the world and rotate the camera.

**Features**

- Custom matrix pipeline using NumPy to apply object and camera transforms and projections
- Configurable camera model which tracks world position and contains basis vectors (forward, up, right), horizontal/vertical FOV, and near/far clipping planes.
- Frustum-based projection matrix and viewport matrix, using perspective division for each vertex (w coordinate).
- Transform helper functions class in the matrix_functions module
- Wireframe and vertex drawing and rendering using Pygame

**Requirements/Libraries and Frameworks Used**

- Python 3.9
- PyGame
- NumPy
- Python Math module

To install: 
```bash
pip install numpy pygame
```


**How To Use**

1. Run the program using:

   ```bash
   python main.py
   ```
2. Move the camera around using W/S to move forward and back, A/D to move left and right, Q/E to move up and down, and the arrow keys to rotate the camera in the respective direction.

-To be added: uploading custom images

**Project Structure**

```
main.py                  # draws the window and draws everything. 
camera.py                # stores the position of the camera as well as its movement and rotation controls. Holds the camera transform.
matrix_functions.py      # helper class containing transformation matrices.
object_3d.py             # applies all the matrix transformations and handles the cube visuals. Does the perspective divide and handles the out of bounds visuals.
projection.py            # Holds the projection transform and screen transform.
```

**Current Status and Issues**

The model right works as it is right now but lacks some polishing. The biggest issue is how the model handles the out of bounds points. Currently, if anything is outside the window the model maps them to (0,0), and the model doesn't draw anything along the 0 axis. However, this could be a problem later on if multiple points in the model accidentally coincide with the axis.
The two next steps I have would be to fix this clipping issue, as well as finding a way to import other models besides the cube to be displayed.

**What I Learned**

- How transformation vertices work (scale, rotate, translate) using matrix multiplication
- Homogeneous coordinates and why the 4th row of matrices are needed (w coordinate)
- The steps of the 3D to 2D pipeline by moving relative to the camera, squishing the projection frustum with a projection matrix, and mapping the result using screen coordinates
- How matrix multiplication works in NumPy using the @ symbol
- Improved my Pygame and NumPy knowledge

**License**

MIT
