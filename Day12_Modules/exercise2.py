#Exercises: Level 2
#Write a function list_of_hexa_colors which returns any number of hexadecimal colors in an array (six hexadecimal numbers written after #. Hexadecimal numeral system is made out of 16 symbols, 0-9 and first 6 letters of the alphabet, a-f. Check the task 6 for output examples).
import random

def list_of_hexa_colors(num_colors):
    hex_chars = '0123456789abcdef'
    colors = []

    for _ in range(num_colors):
        color = '#'+''.join(random.choice(hex_chars) for _ in range(6))
        colors.append(color)

    return colors

print(list_of_hexa_colors(3))

#Write a function list_of_rgb_colors which returns any number of RGB colors in an array.
import random

def list_of_rgb_colors(num_colors):
    colors = []
    
    for _ in range(num_colors):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        colors.append(f"rgb({r}, {g}, {b})")
    
    return colors

print(list_of_rgb_colors(3))

#Write a function generate_colors which can generate any number of hexa or rgb colors.
import random

def generate_colors(color_type, num_colors):
    if color_type == 'hexa':
        return list_of_hexa_colors(num_colors)
    elif color_type == 'rgb':
        return list_of_rgb_colors(num_colors)
    else:
        return []

def list_of_hexa_colors(num_colors):
    hex_chars = '0123456789abcdef'
    colors = []
    
    for _ in range(num_colors):
        color = '#' + ''.join(random.choice(hex_chars) for _ in range(6))
        colors.append(color)
    
    return colors

def list_of_rgb_colors(num_colors):
    colors = []
    
    for _ in range(num_colors):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        colors.append(f"rgb({r}, {g}, {b})")
    
    return colors

print(generate_colors('hexa', 3)) 
print(generate_colors('hexa', 1))  
print(generate_colors('rgb', 3))   
print(generate_colors('rgb', 1))    
