class Solution:
    '''
        Attempt at Day 6
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '6'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.test2Ans       = []
        self.part1TestAns   = 6
        self.part2TestAns   = '12,22'


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input
    
    
    def part1(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test

        connections = {}

        for line in input:
            left_light, multiple_lights = line.split('-')
            right_lights = multiple_lights.split(',')

            for right_light in right_lights:
                connections[left_light] = connections.get(left_light, []) + [right_light]
                connections[right_light] = connections.get(right_light, []) + [left_light]

        corners = [
            node
                for node, adjacents
                in connections.items()
                if len(adjacents) == 2
        ]

        current_walk = {corners[0]: 1}
        next_walk = {}
        visited = set(current_walk.keys())

        while len(set(current_walk.keys()) & set(corners[1:])) == 0:
            for node, paths in current_walk.items():
                for next_node in connections[node]:
                    if next_node in visited:
                        continue
                    
                    next_walk[next_node] = next_walk.get(next_node, 0) + paths

            current_walk = next_walk
            next_walk = {}
            visited |= set(current_walk.keys())

        return int(max(current_walk, key=current_walk.get))
        
        
    def runPart1(self):

        try:
            part1TestAttempt = self.part1()
            assert part1TestAttempt == self.part1TestAns
        except AssertionError as e:
            e.add_note(f'part 1 test ans {part1TestAttempt} is not {self.part1TestAns}')
            raise e
        
        realAttempt = True
        print(self.part1(realAttempt))

    
    def part2(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
            find_coord = '2026'
            coord_1 = 47 + 30 * 1j
            coord_2 = 29 + 59 * 1j
            coord_3 = 56 + 35 * 1j
        else:
            input = self.test
            find_coord = '7'
            coord_1 = 11 + 20 * 1j
            coord_2 = 10 + 22 * 1j
            coord_3 = 12 + 20 * 1j

        connections = {}

        for line in input:
            left_light, multiple_lights = line.split('-')
            right_lights = multiple_lights.split(',')

            for right_light in right_lights:
                connections[left_light] = connections.get(left_light, []) + [right_light]
                connections[right_light] = connections.get(right_light, []) + [left_light]

        corners = [
            node
                for node, adjacents
                in connections.items()
                if len(adjacents) == 2
        ]

        grid = {(first_node := corners[0]) : 0 + 0 * 1j}

        a, b = connections[first_node]

        grid |= {a : 1 + 0 * 1j}
        grid |= {b : 0 + 1 * 1j}

        last_mapped = {a, b}
        while len(last_mapped) > 0:

            next_to_map = {}
            for node in last_mapped:
                for next_node in connections[node]:
                    if next_node not in grid:
                        next_to_map[next_node] = next_to_map.get(next_node, 0) + grid[node]

            for node_to_map, combined_prev in next_to_map.items():

                if combined_prev.real > 0 and combined_prev.imag > 0:
                    grid |= {node_to_map : combined_prev.real // 2 + 1 + (combined_prev.imag // 2+ 1) * 1j}
                elif combined_prev.real > 0:
                    grid |= {node_to_map : combined_prev.real + 1 + 0 * 1j}
                elif combined_prev.imag > 0:
                    grid |= {node_to_map : (combined_prev.imag + 1) * 1j}

            last_mapped = set(next_to_map.keys())

        anchors = [
            grid['1'],
            grid['2'],
            grid['3'],
            grid[find_coord],
        ]

        for flips in range(2):

            anchors = [
                coord.imag + coord.real * 1j
                    for coord
                    in anchors
            ]

            for rotate_90 in range(4):
    
                anchors = [
                    coord * 1j
                        for coord
                        in anchors
                ]

                if (anchors[0] - anchors[1] == coord_1 - coord_2) & (anchors[0] - anchors[2] == coord_1 - coord_3) & (anchors[1] - anchors[2] == coord_2 - coord_3):
                    ans = anchors[3] - anchors[0] + coord_1
                    return str(int(ans.real)) + ',' + str(int(ans.imag))
        
    def runPart2(self):

        try:
            part2TestAttempt = self.part2()
            assert part2TestAttempt == self.part2TestAns
        except AssertionError as e:
            e.add_note(f'part 2 test ans {part2TestAttempt} is not {self.part2TestAns}')
            raise e
        
        realAttempt = True
        print(self.part2(realAttempt))


a = Solution()
a.runPart1()
a.runPart2()