class Solution:
    '''
        Attempt at Day 7
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '7'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.part1TestAns   = '10185,13797'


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
            input = self.test

        raw_instructions = {}
        
        for line in input:
            instruction_parts = line.split(' ')

            raw_instructions[instruction_parts[0]] = raw_instructions.get(instruction_parts[0], []) + [instruction_parts[2:]]

        computed_coordinates = {}
        instruction_to_coordinate = {}
        
        # def parseInstruction(coord: str) -> complex:
        #     print(coord)

        #     if coord in computed_coordinates:
        #         return computed_coordinates[coord]
            
        #     for raw_instruction in raw_instructions[coord]:
        #         try:
        #             match raw_instruction:
        #                 case ['at', loc]:
        #                     re, im =  map(int, loc.split(','))
        #                     computed_coordinates[coord] = re + im * 1j

        #                 case ['between', x, 'and', y]:
        #                     if x not in computed_coordinates:
        #                         computed_coordinates[x] = parseInstruction(x)
                            
        #                     if y not in computed_coordinates:
        #                         computed_coordinates[y] = parseInstruction(y)
                            
        #                     computed_coordinates[coord] = (computed_coordinates[x] + computed_coordinates[y]) / 2

        #                 case [loc, 'from', x]:
        #                     re, im =  map(int, loc.split(','))

        #                     if x not in computed_coordinates:
        #                         computed_coordinates[x] = parseInstruction(x)

        #                     computed_coordinates[coord] = re + im * 1j + computed_coordinates[x]
                    
        #             if computed_coordinates[coord]:
        #                 for go_here in raw_instructions:
        #                     instruction_to_coordinate[go_here] = computed_coordinates[coord]

        #             return computed_coordinates[coord]
                
        #         except Exception as e:
        #             continue

        #     return None

        # def findX(coord: str) -> complex:
            
        #     result = parseInstruction(coord)

        #     if result:
        #         return result

            




        # return str(int(treasure_loc.real)) + ',' + str(int(treasure_loc.imag))
        
    def runPart2(self):
        realAttempt = True
        print(self.part2(realAttempt))


a = Solution()
a.runPart1()
a.runPart2()