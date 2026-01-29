def main():
    global cube_rot, cube_scale
    global sq_rot, sq_scale, shear, reflect

    pygame.init()
    pygame.display.set_mode((800,600), DOUBLEBUF | OPENGL)

    glClearColor(1, 1, 1, 1)      # Background PUTIH
    glEnable(GL_DEPTH_TEST)       # WAJIB untuk 3D

    while True:
        for e in pygame.event.get():
            if e.type == QUIT:
                pygame.quit()
                quit()

            if e.type == KEYDOWN:
                # ===== KUBUS 3D =====
                if e.key == K_a: cube_pos[0] -= 0.2
                if e.key == K_d: cube_pos[0] += 0.2
                if e.key == K_w: cube_pos[1] += 0.2
                if e.key == K_s: cube_pos[1] -= 0.2
                if e.key == K_q: cube_rot += 5
                if e.key == K_e: cube_rot -= 5
                if e.key == K_z: cube_scale += 0.1
                if e.key == K_x: cube_scale -= 0.1

                # ===== PERSEGI 2D =====
                if e.key == K_j: sq_pos[0] -= 0.2
                if e.key == K_l: sq_pos[0] += 0.2
                if e.key == K_i: sq_pos[1] += 0.2
                if e.key == K_k: sq_pos[1] -= 0.2
                if e.key == K_u: sq_rot += 5
                if e.key == K_o: sq_rot -= 5
                if e.key == K_n: sq_scale += 0.1
                if e.key == K_m: sq_scale -= 0.1
                if e.key == K_h: shear = 0.5 if shear == 0 else 0
                if e.key == K_r: reflect *= -1

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # ====== MODE 3D ======
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45, 800/600, 0.1, 50)

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        draw_cube()

        # ====== MODE 2D ======
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluOrtho2D(0, 8, -3, 3)

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        draw_square()

        pygame.display.flip()
        pygame.time.wait(10)
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ================= KUBUS 3D =================
cube_vertices = [
    (-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),
    (-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)
]

cube_edges = [
    (0,1),(1,2),(2,3),(3,0),
    (4,5),(5,6),(6,7),(7,4),
    (0,4),(1,5),(2,6),(3,7)
]

cube_pos = [-3, 0, -8]
cube_rot = 0
cube_scale = 1

def draw_cube():
    glPushMatrix()
    glTranslatef(*cube_pos)
    glRotatef(cube_rot, 1, 1, 0)
    glScalef(cube_scale, cube_scale, cube_scale)

    glColor3f(0, 0, 0)
    glBegin(GL_LINES)
    for edge in cube_edges:
        for v in edge:
            glVertex3fv(cube_vertices[v])
    glEnd()
    glPopMatrix()

# ================= PERSEGI 2D =================
square = [(0,0),(2,0),(2,2),(0,2)]
sq_pos = [1.5, -1]
sq_rot = 0
sq_scale = 1
shear = 0
reflect = 1

def draw_square():
    glPushMatrix()
    glTranslatef(sq_pos[0], sq_pos[1], 0)
    glRotatef(sq_rot, 0, 0, 1)
    glScalef(sq_scale * reflect, sq_scale, 1)

    glColor3f(0, 0, 1)
    glBegin(GL_QUADS)
    for x, y in square:
        glVertex2f(x + shear * y, y)
    glEnd()
    glPopMatrix()

# ================= MAIN =================
def main():
    global cube_rot, cube_scale
    global sq_rot, sq_scale, shear, reflect

    pygame.init()
    pygame.display.set_mode((800, 600), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("UAS Komputer Grafik")

    glClearColor(1, 1, 1, 1)
    glEnable(GL_DEPTH_TEST)

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False

            if event.type == KEYDOWN:
                # === KUBUS 3D ===
                if event.key == K_a: cube_pos[0] -= 0.2
                if event.key == K_d: cube_pos[0] += 0.2
                if event.key == K_w: cube_pos[1] += 0.2
                if event.key == K_s: cube_pos[1] -= 0.2
                if event.key == K_q: cube_rot += 5
                if event.key == K_e: cube_rot -= 5
                if event.key == K_z: cube_scale += 0.1
                if event.key == K_x: cube_scale -= 0.1

                # === PERSEGI 2D ===
                if event.key == K_j: sq_pos[0] -= 0.2
                if event.key == K_l: sq_pos[0] += 0.2
                if event.key == K_i: sq_pos[1] += 0.2
                if event.key == K_k: sq_pos[1] -= 0.2
                if event.key == K_u: sq_rot += 5
                if event.key == K_o: sq_rot -= 5
                if event.key == K_n: sq_scale += 0.1
                if event.key == K_m: sq_scale -= 0.1
                if event.key == K_h: shear = 0.5 if shear == 0 else 0
                if event.key == K_r: reflect *= -1

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # ===== MODE 3D =====
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45, 800/600, 0.1, 50)

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        draw_cube()

        # ===== MODE 2D =====
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluOrtho2D(0, 8, -3, 3)

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        draw_square()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

# WAJIB ADA
if __name__ == "__main__":
    main()
