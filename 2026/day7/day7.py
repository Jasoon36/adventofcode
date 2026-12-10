class Solution:
    '''
        Attempt at Day 7
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '7'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.test2          = self.read('input_test2.txt')
        self.part1TestAns   = '10185,13797'
        self.part2TestAns   = '1,33'


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input
    

    def part1(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test

        raw_instructions = {
            (instruction_parts := line.split(' '))[0] : instruction_parts[2:]
                for line
                in input
        }

        computed_coordinates = {}
        
        def parseInstruction(coord: str) -> complex:

            if coord in computed_coordinates:
                return computed_coordinates[coord]


            match raw_instructions[coord]:
                case ['at', loc]:
                    re, im =  map(int, loc.split(','))
                    computed_coordinates[coord] = re + im * 1j

                case ['between', x, 'and', y]:
                    if x not in computed_coordinates:
                        computed_coordinates[x] = parseInstruction(x)
                    
                    if y not in computed_coordinates:
                        computed_coordinates[y] = parseInstruction(y)
                    
                    computed_coordinates[coord] = (computed_coordinates[x] + computed_coordinates[y]) / 2

                case [loc, 'from', x]:
                    re, im =  map(int, loc.split(','))

                    if x not in computed_coordinates:
                        computed_coordinates[x] = parseInstruction(x)

                    computed_coordinates[coord] = re + im * 1j + computed_coordinates[x]
                    
            return computed_coordinates[coord]

        shovel_loc = parseInstruction('SHOVEL')

        return str(int(shovel_loc.real)) + ',' + str(int(shovel_loc.imag))
        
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
        else:
            input = self.test2

        raw_instructions = {}
        
        for line in input:
            instruction_parts = line.split(' ')

            raw_instructions[instruction_parts[0]] = raw_instructions.get(instruction_parts[0], []) + [instruction_parts[2:]]

        def parseCoordinates(loc: str) -> complex:
            re, im =  map(int, loc.split(','))
            return re + im * 1j


        computed_coordinates = {}
        instruction_to_coordinates = {}

        similarities = {}

        is_vec_from = []
        is_between = []

        for instruction in input.copy():
            instruction_parts = instruction.split(' ')

            match instruction_parts:
                case [node, 'is', vector, 'from', loc]:
                    for other_instruction in is_vec_from:
                        a, _, other_vector, __, b = other_instruction.split(' ')
                        if vector == other_vector:
                            print('hi')
                            if node == a:
                                similarities[b] = similarities.get(b, []) + [loc]
                                similarities[loc] = similarities.get(loc, []) + [b]
                            elif loc == b:
                                similarities[a] = similarities.get(a, []) + [node]
                                similarities[node] = similarities.get(node, []) + [a]

                    is_vec_from.append(instruction)
                            
                case [node, 'is', 'between', x, 'and', y]:
                    for other_instruction in is_between:
                        a, _, __, b, ___, c = other_instruction.split(' ')
                        if x == b and y == c:
                            similarities[a] = similarities.get(a, []) + [node]
                            similarities[node] = similarities.get(node, []) + [a]
                        elif node == a and y == c:
                            similarities[b] = similarities.get(b, []) + [x]
                            similarities[x] = similarities.get(x, []) + [b]
                        elif node == a and x == b:
                            similarities[c] = similarities.get(c, []) + [y]
                            similarities[y] = similarities.get(y, []) + [c]

                    is_between.append(instruction)
            

        def reduceInputs(input):

            n = len(input)

            while input:

                remaining = []

                for instruction in input:
                    instruction_parts = instruction.split(' ')
                    instruction_message = ' '.join(instruction_parts[2:])

                    match instruction_parts:
                        case [node, 'is', 'at', loc]:
                        # get terminating nodes
                            computed_coordinates[node] = parseCoordinates(loc)
                            instruction_to_coordinates[instruction_message] = computed_coordinates[node]

                        case [node, 'is', vector, 'from', loc]:
                            parsed_vector = parseCoordinates(vector)
                            if loc in computed_coordinates:
                                computed_coordinates[node] = parsed_vector + computed_coordinates[loc]
                                instruction_to_coordinates[instruction_message] = computed_coordinates[node]
                            elif node in computed_coordinates:
                                computed_coordinates[loc] = computed_coordinates[node] - parsed_vector
                                instruction_to_coordinates[instruction_message] = computed_coordinates[node]
                            elif instruction_message in instruction_to_coordinates:
                                computed_coordinates[node] = instruction_to_coordinates[instruction_message]
                            else:
                                remaining.append(instruction)

                        case [node, 'is', 'between', x, 'and', y]:
                            if x in computed_coordinates and y in computed_coordinates:
                                computed_coordinates[node] = (computed_coordinates[x] + computed_coordinates[y]) / 2
                                instruction_to_coordinates[instruction_message] = computed_coordinates[node]
                            elif node in computed_coordinates and y in computed_coordinates:
                                computed_coordinates[x] = 2 * computed_coordinates[node] - computed_coordinates[y]
                                instruction_to_coordinates[instruction_message] = computed_coordinates[node]
                                print('here')
                            elif node in computed_coordinates and x in computed_coordinates:
                                computed_coordinates[y] = 2 * computed_coordinates[node] - computed_coordinates[x]
                                instruction_to_coordinates[instruction_message] = computed_coordinates[node]
                            elif instruction_message in instruction_to_coordinates:
                                computed_coordinates[node] = instruction_to_coordinates[instruction_message]
                            else:
                                remaining.append(instruction)


                        case _:
                            remaining.append(instruction)

                if len(remaining) == n:
                    break
                
                input = remaining
                n = len(input)
                print(len(computed_coordinates))


            # eh need to figure out more instruction matching and nodes sharing coordinates
            # for instruction in input:
            #     instruction_parts = instruction.split(' ')
            #     instruction_message = ' '.join(instruction_parts[2:])

            return input

        input = reduceInputs(input)

        for k, v in similarities.items():
            if k in computed_coordinates:
                for j in v:
                    computed_coordinates[j] = computed_coordinates[k]
        print(len(computed_coordinates))
        print(computed_coordinates)
        print(similarities)
        
        # for i in input:
        #     print(i)

        # for k,v in computed_coordinates.items():
        #     print(k, v)

        # check i still get the correct part 1 ans
        # shovel_loc = computed_coordinates['SHOVEL']
        # print(str(int(shovel_loc.real)) + ',' + str(int(shovel_loc.imag)))

        treasure_loc = computed_coordinates['X']

        return str(int(treasure_loc.real)) + ',' + str(int(treasure_loc.imag))

        # return str(int(treasure_loc.real)) + ',' + str(int(treasure_loc.imag))
        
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