
import math
from turtle import position
import numpy as np
from PIL import Image
from ursina import (Ursina, Entity, EditorCamera, DirectionalLight, AmbientLight,
                    Mesh, Text, Texture, Vec2, Vec3, camera, color, window, time,
                    application)
from ursina.shaders import lit_with_shadows_shader
 ##         V1 Visual engine and notes 
 ## Mountains  is north-west.
 ## Forest     is north-east.
 ## Plains     is south-west 
 ## The lake   is south-east.
 ## A river runs from the mountains down to the lake.
 ## - River is made so You can walk from the plains to the forest without entering the mountains
 ##
 
#           Variables and Enviornment details 
map_size = 100 

mountain_reach = 50 # this is around 250(50*50) tiles of the 1000 (100*100) --> one quarter 

lake_x = 82
lake_y = 82
lake_r = 11
river_w = 7

plain = 0
forest = 1
mountain = 2
river = 3
lake = 4


## dec 
num_rock = 30
num_tree = 100
num_bushes = 50

rock_light = color.rgb32(150, 150, 150)
rock_medium = color.rgb32(120, 120, 120)
rock_dark = color.rgb32(90, 90, 90)
pine_trunk = color.rgb32(85, 60, 40)
pine_dark = color.rgb32(40, 80, 50)
pine_medium = color.rgb32(50, 100, 60)
pine_light = color.rgb32(70, 130, 80)
snow = color.rgb32(250, 240, 245)
bush_dark = color.rgb32(45, 90, 45)
bush_light = color.rgb32(65, 120, 60)
berry = color.rgb32(200, 45, 60)
berry_light =  color.rgb32(230, 100, 110)
shadow = color.rgba32(0, 0, 0, 70)



terrain_rgbs = [
    (10, 150, 70),  
    (50, 90, 45),    
    (120, 120, 115), 
    (45, 95, 150),  
    (45, 95, 150),   
]

Spatial_Directions = [
    (0, 1),  # N
    (1, 0), # E
    (0, -1),  # S
    (-1, 0), # W
    (1, 1), # NE
    (-1, 1), # NW
    (1, -1), # SE
    (-1, -1), # SW
]

void = color.rgb32(0, 0, 0) 
tick_timer = 0
tick_length = 2
tick_count = 0


#3x3 tiles the function will be written as a vertex on a simple 2D graph (0, 0) --> transform

#           Functions 
 
def meshBiome(x, y):
    wave_one = 3 * math.sin(y * 0.10)
    wave_two = 3 * math.cos(x * 0.10)
    return wave_one + wave_two

def build_terrain():
    terrain = np.full((map_size, map_size), plain, dtype=np.uint8)
    for x in range(map_size):
        for y in range(map_size):
            edgeMesh = meshBiome(x, y)
            distance_from_corner = math.hypot(x, y)
            if distance_from_corner < mountain_reach + edgeMesh:
                terrain[x][y] = mountain
                continue
            east_enough = x > 52 + edgeMesh
            north_enough = y < 46 + edgeMesh
            if east_enough and north_enough:
                terrain[x][y] = forest

    for x in range(map_size):
        for y in range(map_size):
            distance_from_lake = math.hypot(x - lake_x, y - lake_y)
            if distance_from_lake < lake_r + meshBiome(x, y) * 0.4:
                terrain[x][y] = lake
    
    Make_river(terrain) # gonna use a seperate func for this 
    
    return (terrain)

def Make_river(terrain):
    river_x = 15.0
    river_y = 15.0
    safety = 0
    while safety < 5000:
        safety += 1
        gapX = lake_x - river_x
        gapY = lake_y - river_y
        distance_to_lake = math.hypot(gapX, gapY)
        if distance_to_lake < lake_r:
            break
        angle_L = math.atan2(gapY, gapX)
        bend = 0.5 * math.sin(river_x * 0.15) + 0.35 * math.cos(river_y * 0.20)
        angle = angle_L + bend    

        river_x += math.cos(angle) * 0.5
        river_y += math.sin(angle) * 0.5

        paint_circle(terrain, river_x, river_y, river_w / 2.0, river)

def paint_circle(terrain, center_x, center_y, radius, terrain_binary):
    lowest_x = int(center_x - radius) - 1
    highest_x = int(center_x + radius) + 1
    lowest_y = int(center_y - radius) - 1
    highest_y = int(center_y + radius) + 1

    for x in range(lowest_x, highest_x + 1):
        for y in range(lowest_y, highest_y + 1):
            if x < 0 or x >= map_size or y < 0 or y >= map_size:
                continue
            if math.hypot(x - center_x, y - center_y) <= radius: 
                terrain[x][y] = terrain_binary

def walkable(terrain,x, y):
    if x >= map_size or x < 0: return False
    if y >= map_size or y < 0: return False
    if terrain[x][y] == mountain or terrain[x][y] == river: return False
    return True

def texture(terrain):
    picture = np.zeros((map_size, map_size, 3), dtype=np.uint8)
    
    for terrain_binary in range(len(terrain_rgbs)): 
        red, green, blue = terrain_rgbs[terrain_binary]
        tiles = (terrain == terrain_binary)
        picture[tiles] = (red, green, blue)

    picture = np.swapaxes(picture, 0, 1)
    picture = np.flipud(picture)

    image = Image.fromarray(picture, 'RGB')
    return Texture(image, filtering=None)

class fieldDec:
    def __init__(self, terrain, rng):
        self.terrain = terrain
        self.rng = rng
        for i in range(num_rock):
            x, y = self.find_tile(mountain)
            self.build_rock(x, y)
        for i in range(num_tree):
            x, y = self.find_tile(forest)
            self.build_pine(x, y)
        for i in range(num_bushes):
            x, y = self.find_tile(plain)
            self.build_bush(x, y)

    def find_tile(self, kind):
        for i in range(10000):
            x = int(self.rng.integers(0, map_size))
            y = int(self.rng.integers(0, map_size))
            if self.terrain[x][y] == kind:
                return x, y
        return map_size // 2, map_size // 2

    def rand(self, low, high):
        return float(self.rng.uniform(low, high))

    def make_cone(self, radius, height, segments=12):
        vertices = []
        triangles = []
        vertices.append(Vec3(0, height, 0))
        step = 0
        while step < segments:
            angle = (step / segments) * 2 * math.pi
            base_x = math.cos(angle) * radius
            base_z = math.sin(angle) * radius
            vertices.append(Vec3(base_x, 0, base_z))
            step += 1
        center = len(vertices)
        vertices.append(Vec3(0, 0, 0))
        side = 0
        while side < segments:
            a = 1 + side
            b = 1 + ((side + 1) % segments)
            triangles.append((0, a, b))
            triangles.append((center, b, a))
            side += 1
        cone = Mesh(vertices=vertices, triangles=triangles, mode='triangle')
        cone.generate_normals()
        return cone

    def shadow_at(self, obj, size):
        Entity(model='circle', color=shadow, rotation_x=90, scale=size,
               position=(obj.x, 0.015, obj.z))

    def build_rock(self, tile_x, tile_y):
        obj = Entity(position=(tile_x + 0.5, 0, tile_y + 0.5))
        base = self.rand(0.9, 1.15)
        Entity(parent=obj, model='cube', color=rock_dark, shader=lit_with_shadows_shader,
               scale=(base, base * 0.7, base), position=(0, base * 0.2, 0),
               rotation=(self.rand(-15, 15), self.rand(0, 90), self.rand(-15, 15)))
        chunks = int(self.rng.integers(2, 4))
        c = 0
        while c < chunks:
            c += 1
            if c == 1:
                col = rock_light
            else:
                col = rock_medium
            size = self.rand(0.4, 0.75)
            Entity(parent=obj, model='cube', color=col, shader=lit_with_shadows_shader,
                   scale=(size, size, size),
                   position=(self.rand(-0.35, 0.35), self.rand(0.25, 0.55), self.rand(-0.35, 0.35)),
                   rotation=(self.rand(0, 90), self.rand(0, 90), self.rand(0, 90)))
        obj.rotation_y = self.rand(0, 360)
        self.shadow_at(obj, 1.2)

    def build_pine(self, tile_x, tile_y):
        obj = Entity(position=(tile_x + 0.5, 0, tile_y + 0.5))
        trunk = self.rand(0.45, 0.6)
        Entity(parent=obj, model='cube', color=pine_trunk, shader=lit_with_shadows_shader,
               scale=(0.16, trunk, 0.16), position=(0, trunk / 2, 0))
        skirts = [
            (0.35, 0.62, 0.85, pine_dark),
            (0.85, 0.48, 0.80, pine_medium),
            (1.35, 0.32, 0.75, pine_light),
        ]
        for skirt_y, radius, height, col in skirts:
            Entity(parent=obj, model=self.make_cone(radius, height), color=col,
                   shader=lit_with_shadows_shader, position=(0, skirt_y, 0))
        obj.rotation_y = self.rand(0, 360)
        self.shadow_at(obj, 1.4)

    def build_bush(self, tile_x, tile_y):
        obj = Entity(position=(tile_x + 0.5, 0, tile_y + 0.5))
        clumps = int(self.rng.integers(2, 4))
        c = 0
        while c < clumps:
            c += 1
            if c == 1:
                col = bush_dark
                size = 0.6
            else:
                col = bush_light
                size = self.rand(0.4, 0.55)
            Entity(parent=obj, model='sphere', color=col, shader=lit_with_shadows_shader,
                   scale=(size, size * 0.8, size),
                   position=(self.rand(-0.2, 0.2), 0.28, self.rand(-0.2, 0.2)))
        berries = int(self.rng.integers(5, 9))
        b = 0
        while b < berries:
            b += 1
            if b % 3 == 0:
                col = berry_light
            else:
                col = berry
            Entity(parent=obj, model='sphere', color=col, shader=lit_with_shadows_shader,
                   scale=(0.14, 0.14, 0.14),
                   position=(self.rand(-0.3, 0.3), self.rand(0.36, 0.58), self.rand(-0.3, 0.3)))
        obj.rotation_y = self.rand(0, 360)
        self.shadow_at(obj, 0.9)

class rabbit():

    def __init__(self, terrain):
        self.terrain = terrain
        self.location = 2,2
        self.spatial_directions = []

    def rabbit_spawn(self):
        while True:
            x = np.random.randint(0, map_size)
            y = np.random.randint(0, map_size)
            if walkable(self.terrain, x, y):
                self.location = (x, y)
                return (x, y)
    def create_rabbit(self, x, y):
            rabbit = Entity(model='sphere', color=color.white, position=(x, 0.25, y), scale=0.5)

    def intel(self):
        pass




app = Ursina(
    title='NeuralEnviorment - regions',
    borderless=False,
    development_mode=False
    )


window.color = void
window.exit_button.visible = False
rng = np.random.default_rng()
terrain = build_terrain()
text = texture(terrain)

Entity(model='quad', texture=text, rotation_x=90,
       scale=(map_size, map_size), position=(map_size/2, 0, map_size/2))
DirectionalLight(shadows=False, rotation=(45, -35, 0), color=color.rgb32(255, 250, 235))
AmbientLight(color=color.rgba32(150, 165, 190, 255))
fieldDec(terrain, rng)
EditorCamera()


rab = rabbit(terrain)
spawn = rab.rabbit_spawn()
spawn_x = spawn[0]
spawn_y = spawn[1]
rab.create_rabbit(spawn_x, spawn_y)


def update():
    global tick_timer, tick_count
    tick_timer = tick_timer + time.dt
    if tick_timer >= tick_length:
        tick_timer = 0
        tick_count += 1
        print("tick", tick_count, "Rabbit location:", rab.location)


app.run()

