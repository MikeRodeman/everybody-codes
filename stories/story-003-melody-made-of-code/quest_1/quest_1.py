from typing import NamedTuple
from collections import defaultdict

class Scale(NamedTuple):
    identifier: int
    red: int
    green: int
    blue: int
    shine: int = 0 # Default to 0 for Part 1.

def parse_input(filename: str) -> list[Scale]:
    scales = []

    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    
    for line in lines:
        identifier, components = line.split(':')
        
        identifier = int(identifier)

        components = components.split()
        int_components = []
        
        for component in components:
            binary = ''.join('0' if letter.islower() else '1' for letter in component)
            int_components.append(int(binary, 2))

        scale = Scale(identifier, *int_components)
        scales.append(scale)
            
    return(scales)

def part_1(scales: list[Scale]) -> int:
    return sum(scale.identifier for scale in scales if scale.green > scale.red and scale.green > scale.blue)

def part_2(scales: list[Scale]) -> int:
    highest_shine = max(scale.shine for scale in scales)
    
    darkest_scale = min((scale for scale in scales if scale.shine == highest_shine),
                        key=lambda x: x.red + x.green + x.blue)
    
    return darkest_scale.identifier

def part_3(scales: list[Scale]) -> int:
    groups = defaultdict(list)

    for scale in scales:
        if 30 < scale.shine < 33:
            continue

        colors = [scale.red, scale.green, scale.blue]
        max_color = max(colors)

        if colors.count(max_color) > 1:
            continue

        if max_color == scale.red:
            dominant_color = 'red'
        elif max_color == scale.green:
            dominant_color = 'green'
        else:
            dominant_color = 'blue'

        finish = 'matte' if scale.shine <= 30 else 'shiny'

        groups[(dominant_color, finish)].append(scale.identifier)

    largest_group = max(groups.values(), key=len)

    return sum(largest_group)

if __name__ == '__main__':
    part_1_notes = parse_input('part_1_notes.txt')
    print('Part 1:', part_1(part_1_notes))

    part_2_notes = parse_input('part_2_notes.txt')
    print('Part 2:', part_2(part_2_notes))

    part_3_notes = parse_input('part_3_notes.txt')
    print('Part 3:', part_3(part_3_notes))
    