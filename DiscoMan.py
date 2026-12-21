import pygame, math, time


#init
pygame.init()
screen_width = pygame.display.Info().current_w
screen_height = pygame.display.Info().current_h
scale = 200
x_offset = 0
y_offset = 0
screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
pygame.display.set_caption("DiscoMan! By Will Ruffinott")
display_text = "DiscoMan! By Will Ruffinott - LinkedIn: | Github: |"

def convert_to_centered_zero(x, y):
    return [(x+(screen_width/2)), (-y+(screen_height/2))]

def draw_frame(rotation, color, background, outline, inline, body, text):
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
   0

#Run till quit
running = True
count = 0
color = pygame.Color(0, 0, 0)
movement_speed = 200
draw_background(1)
while running:
    color.hsva = (count, 60, 100, 100)
    start_time = time.perf_counter()
    draw_frame(count, color, False, True, True, True, True) #(128, 64, 32)
    end_time = time.perf_counter()
    final_time = end_time - start_time

    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT or keys[pygame.K_ESCAPE]:
            running = False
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

    print("Count: " + str(count) + " FPS: " + str((1/final_time)) + " Scale: " + str(scale))
    count += 100*final_time # rate * per second
    if(count > 360):
        count = 0 
        


