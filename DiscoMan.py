import pygame, math, time, os


#"Ether Disco" Kevin MacLeod (incompetech.com)
#Licensed under Creative Commons: By Attribution 3.0 License
#http://creativecommons.org/licenses/by/3.0/


#init
pygame.init()
pygame.font.init()
subtitle_font = pygame.font.SysFont("arial", 32, bold=True)
current_subtitle = ""
screen_width = pygame.display.Info().current_w
screen_height = pygame.display.Info().current_h
screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
pygame.display.set_caption("DiscoMan! By Will Ruffinott")


pygame.mixer.init()
music_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Ether_Disco_Kevin_MacLeod.mp3")
if os.path.exists(music_path):
    pygame.mixer.music.load(music_path)
    pygame.mixer.music.set_volume(0.35)
    pygame.mixer.music.play(-1)
else:
    print(f"Audio file not found: {music_path}")

def convert_to_centered_zero(x, y):
    return [(x+(screen_width/2)), (-y+(screen_height/2))]

def draw_frame(rotation, color, background, outline, inline, body, show_text, text):
    if(background):
        draw_background(rotation)
    else:
        screen.fill((128, 128, 128))
    #pygame.draw.line(screen, (0, 0, 0), (0, screen_height/2), (screen_width, screen_height/2))
    #pygame.draw.line(screen, (0, 0, 0), (screen_width/2, 0), (screen_width/2, screen_height))
    if(inline):
        draw_inline(rotation)
    if(outline):
        draw_outline(rotation)
    if(body):
        draw_body(rotation, color)
    if(text):
        draw_moving_text(rotation, 'A', convert_to_centered_zero(0, 0))

    if(show_text):
        draw_subtitle(text)
    pygame.display.update()


def draw_body(rotation, base_color):
    rotation_in_radians = math.radians(rotation)
    sin_of_rotation_in_radians = math.sin(rotation_in_radians)
    for i in range(360):
        i_in_radians = math.radians(i)
        coordinates = convert_to_centered_zero((((scale/2)*sin_of_rotation_in_radians*math.sin(i_in_radians))+x_offset), ((scale/2)*math.cos(i_in_radians))+y_offset)
        size = (scale/200)+(scale/5)+((scale/5)*(math.sin(rotation_in_radians+i_in_radians)))
        brightness = 0.7 - 0.1 * math.sin(i_in_radians * 2)
        red = int(base_color[0] * brightness)
        green = int(base_color[1] * brightness)
        blue = int(base_color[2] * brightness)
        color = pygame.Color(red, green, blue, 255 - 255*int(abs(math.cos(i_in_radians/2))))
        pygame.draw.circle(screen, color, coordinates, size)#, int(scale/2))



def draw_inline(rotation):
    dimensions = (scale*math.sin(math.radians(rotation)), scale)
    pygame.draw.ellipse(screen, (255, 255, 255), pygame.Rect(convert_to_centered_zero(x_offset,y_offset)[0]-dimensions[0]/2, convert_to_centered_zero(x_offset, y_offset)[1]-dimensions[1]/2, dimensions[0], dimensions[1]))

def draw_outline(rotation):
    rotation_in_radians = math.radians(rotation)
    sin_of_rotation_in_radians = math.sin(rotation_in_radians)
    for i in range(360):
        i_in_radians = math.radians(i)
        coordinates = convert_to_centered_zero((((scale/2)*sin_of_rotation_in_radians*math.sin(i_in_radians)))+x_offset, ((scale/2)*math.cos(i_in_radians))+y_offset)
        size = (scale/40)+(scale/5)+((scale/5)*(math.sin(i_in_radians+rotation_in_radians)))
        pygame.draw.circle(screen, (0,0,0), coordinates, size)

def draw_background(rotation):
    color = pygame.Color(0, 0, 0)
    color.hsva = ((rotation)%360, 100, 100, 100)
    screen.fill(color)
    for i in range (int(min(screen_width, screen_height))):
        color.hsva = ((rotation+i)%360, 100, 100, 100)
        pygame.draw.circle(screen, color, convert_to_centered_zero(0, 0), int((min(screen_width, screen_height))-i), 2)

def draw_moving_text(rotation, text, position):
   0 #TODO: this will come in the future

def draw_subtitle(text):
    if not text:
        return

    banner = pygame.Surface((screen_width, 80), pygame.SRCALPHA)
    banner.fill((0, 0, 0, 180))
    screen.blit(banner, (0, screen_height - 100))


    text_surface = subtitle_font.render(text, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=(screen_width // 2, screen_height - 60))
    screen.blit(text_surface, text_rect)


#Run till quit
running = True
count = 0
color = pygame.Color(0, 0, 0)
movement_speed = 400
scale = 200
x_offset = 0
y_offset = 0
demo_movement = False
presentation_mode = True
draw_background(1)
layers = [False, not presentation_mode, not presentation_mode, not presentation_mode, False]
presentation_start_time = time.perf_counter()
presentation_current_time = 0
presentation_script = [
    (0.0,  "Hello! This is a quick showcase of my demo program: DiscoMan!", [False, False, False, False, True], "center"),
    (6.0,  "It's a simple pseudo 3D showcase, using Pygame as its graphics engine.", [False, False, False, False, True], "center"),
    (12.5, "Let me show you!", [False, True, True, True, True], "center"),
    (15.5, "We can move up", [False, True, True, True, True], "up"),
    (19.5, "and down", [False, True, True, True, True], "down"),
    (23.5, "and all around!", [False, True, True, True, True], "around"),
    (26.5, "We can shrink and grow", [False, True, True, True, True], "shrink_grow"),
    (30.0, "and even put on a little show!", [False, True, True, True, True], "show"),
    (35.5, "As a bonus, we can also turn on and off the different graphical layers", [False, True, True, True, True], "center"),
    (39.5, "Now it's a rainbow Crossaint!", [False, True, False, True, True], "center"),
    (45.5, "Oops! Now it's just a shadow!", [False, True, False, False, True], "center"),
    (51.5, "Here is every combination in quick succession", [False, True, True, True, True], "center"),
    (54.0, "1/8: No layers (Empty canvas)",                 [False, False, False, False, True], "center"),
    (56.0, "2/8: Outline only (Shadow)",                    [False, True,  False, False, True], "center"),
    (58.0, "3/8: Inline only (Head)",                 [False, False, True,  False, True], "center"),
    (60.0, "4/8: Outline + Inline (Backfill)",             [False, True,  True,  False, True], "center"),
    (62.0, "5/8: Body only (Floating color)",               [False, False, False, True,  True], "center"),
    (64.0, "6/8: Outline + Body (Rainbow croissant)",       [False, True,  False, True,  True], "center"),
    (66.0, "7/8: Inline + Body (No outline)",                [False, False, True,  True,  True], "center"),
    (68.0, "8/8: Outline + Inline + Body (Full DiscoMan!)", [False, True,  True,  True,  True], "center"),
    (70.0, "I hope you enjoyed!", [False, True, True, True, True], "center"),
    (73.0, "Let me know what you think!", [False, True, True, True, True], "center"),
    (76.0, "Email: wrr4260@g.rit.edu    |    LinkedIn: https://www.linkedin.com/in/william-ruffinott/     |     Github: https://github.com/Melted-Iceberg", [False, True, True, True, True], "show")
]
script_index = 0
current_text = ""
current_move = "center"
while running:
    color.hsva = (count, 60, 100, 100)
    start_time = time.perf_counter()
    draw_frame(count, color, layers[0], layers[1], layers[2], layers[3], layers[4], current_text) #(128, 64, 32)
    end_time = time.perf_counter()
    final_time = end_time - start_time

    count_radians = math.radians(count)
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT or keys[pygame.K_ESCAPE]:
            running = False

    if presentation_mode:
        presentation_current_time = time.perf_counter() - presentation_start_time

        if script_index < len(presentation_script):
            target_time, message, layer_config, next_move = presentation_script[script_index]
            if presentation_current_time >= target_time:
                print(message)
                current_text = message
                layers = layer_config
                current_move = next_move
                script_index += 1



        blend = min(1.0, 5.0 * final_time)

        if current_move == "center":
            x_offset += (0 - x_offset) * blend
            y_offset += (0 - y_offset) * blend
            scale += (200 - scale) * blend
        elif current_move == "up":
            y_offset += 100 * final_time
        elif current_move == "down":
            y_offset -= 200 * final_time
        elif current_move == "around":
            target_x = 300 * math.cos(count_radians * 2)
            target_y = 200 * math.sin(count_radians * 2)
            x_offset += (target_x - x_offset) * blend
            y_offset += (target_y - y_offset) * blend
            scale += (200 - scale) * blend
        elif current_move == "shrink_grow":
            target_scale = 200 + 150 * math.sin(count_radians * 3)
            x_offset += (0 - x_offset) * blend
            y_offset += (0 - y_offset) * blend
            scale += (target_scale - scale) * blend
        elif current_move == "show":
            target_x = 400 * 2 * math.cos(count_radians)
            target_y = (400 / 4 * math.sin(count_radians)) - 150
            target_scale = 100 * math.pow(3, (math.sin(count_radians) + 1))
            x_offset += (target_x - x_offset) * blend
            y_offset += (target_y - y_offset) * blend
            scale += (target_scale - scale) * blend

    else:
        for event in pygame.event.get():
            if(keys[pygame.K_w]):
                scale+=movement_speed * final_time
            if(keys[pygame.K_s]):
                scale-=movement_speed * final_time
            if(keys[pygame.K_a]):
                x_offset-=movement_speed * final_time
            if(keys[pygame.K_d]):
                x_offset+=movement_speed * final_time
            if(keys[pygame.K_r]):
                y_offset+=movement_speed * final_time
            if(keys[pygame.K_f]):
                y_offset-=movement_speed * final_time
            if(keys[pygame.K_t]):
                demo_movement = not demo_movement
                if demo_movement:
                    print("Switching to Demo Scene")
                    movement_speed = 400
                else:
                    print("Switching to Manual Control")
                    movement_speed = 800
                    x_offset = 0
                    y_offset = 0
                    scale = 200


        if demo_movement:
            x_offset = movement_speed * 2 * math.cos(count_radians)
            y_offset = (movement_speed/4 * math.sin(count_radians))-150
            scale = 100*math.pow(3, (math.sin(count_radians)+1))
            

        print("Count: " + str(count) + " FPS: " + str((1/final_time)) + " Scale: " + str(scale) + " Time: " + str(time.perf_counter()))
    count += 100*final_time # rate * per second
    if(count > 360):
        count = 0 
        


