import pygame
import sys
import numpy as np

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
FPS = 20

class Things:
    def __init__(self, 
                 mass = 10 * np.random.rand(4),
                 positions = 600 * np.random.rand(4, 2), 
                 velocities = -2 + 4 * np.random.rand(4, 2),
                 trail = [],
                 noObjects = 4,
                 g = 10):
        
        self.mass = mass
        self.noObjects = noObjects
        self.positions = positions
        self.velocities = velocities
        self.trail = trail
        self.g = g
    
    def calculateF(self, i, j):
        direction = self.positions[j] - self.positions[i]
        distance = np.linalg.norm(direction)
        if distance == 0:
            return  # skip self-force
        direction = direction / distance
        force_mag = self.g * self.mass[i] * self.mass[j] / (distance ** 2)
        force = direction * force_mag
        self.velocities[i] += force * 10

    def update(self):
        averagePosition = np.mean(self.positions, axis=0)
        for i in range(self.noObjects):
            for j in range(self.noObjects):
                if i == j:
                    continue
                self.calculateF(i, j)
            
        # store current positions in trail
        self.trail.append(np.copy(self.positions) + np.array([400, 300]) - averagePosition)
        # limit trail length
        if len(self.trail) > 30:  # keep last 30 frames
            self.trail.pop(0)
        self.positions += self.velocities + np.array([400, 300]) - averagePosition

    def draw(self):
        averagePosition = np.zeros(2)
        for i in range(len(self.trail) - 1, -1, -1):  # go backward through 
            shade = int(255 * (i / len(self.trail)))  # older = darker
            colour = (shade, shade, shade)
            for j in range(self.noObjects):
                x, y = self.trail[i][j]
                pygame.draw.circle(screen, colour, (int(x), int(y)), 2)

        for i in range(self.noObjects):
            averagePosition += self.positions[i] / self.noObjects
            pygame.draw.circle(
                screen,
                (200, 200, 200),
                (int(self.positions[i][0]), int(self.positions[i][1])),
                max(2, int(self.mass[i]))
            )
        

def main():
    o = Things()
    running = True
    trainingMode = False  # start unpaused

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_t:
                trainingMode = not trainingMode
                print(f"\n>>> Mode: {'PAUSED' if trainingMode else 'SIMULATION'}\n")

        screen.fill((0, 0, 0))

        # Only update when not paused
        if not trainingMode:
            o.update()

        o.draw()

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == '__main__':
    main()
