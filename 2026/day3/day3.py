class Solution:
    '''
        Attempt at Day 3
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '3'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.part1TestAns   = 5
        self.part2TestAns   = 6


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input

    def find_squares(self, pos, forest: dict) -> int:

        top_left_corner = pos
        square_length = 1

        squares = 0
        while True:
            try:
                other_corners = (
                    forest[pos + square_length],
                    forest[pos + square_length * 1j],
                    forest[pos + square_length + square_length * 1j],
                )

                if other_corners == ('#','#','#'):
                    squares += 1
                
                square_length += 1

            except KeyError:
                break
        
        return squares
    
    def part1(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test
            
        forest = {
            i + j * 1j : char
                for i, line in enumerate(input)
                for j, char in enumerate(line)
        }

        squares = 0
        for pos, grid in forest.items():
            if grid == '#':
                squares += self.find_squares(pos, forest)

        return squares
        
    def runPart1(self):

        try:
            part1TestAttempt = self.part1()
            assert part1TestAttempt == self.part1TestAns
        except AssertionError as e:
            e.add_note(f'part 1 test ans {part1TestAttempt} is not {self.part1TestAns}')
            raise e
        
        realAttempt = True
        print(self.part1(realAttempt))


    def find_squares2(self, pos, forest: dict) -> int:

        top_left_corner = pos
        square_length = 1

        squares = 0
        while True:
            total_keyerrors = 0
            for rotation in range(square_length):
                try:
                    vector_1 = (square_length - rotation) + rotation * 1j
                    vector_2 = - rotation + (square_length - rotation) * 1j

                    other_corners = (
                        forest[pos + vector_1],
                        forest[pos + vector_2],
                        forest[pos + vector_1 + vector_2],
                    )

                    if other_corners == ('#','#','#'):
                        squares += 1
                    

                except KeyError:
                    total_keyerrors += 1

            if total_keyerrors == square_length:
                break
            else:
                square_length += 1
        
        return squares
    
    def part2(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test
            
        forest = {
            i + j * 1j : char
                for i, line in enumerate(input)
                for j, char in enumerate(line)
        }

        squares = 0
        for pos, grid in forest.items():
            if grid == '#':
                squares += self.find_squares2(pos, forest)

        return squares
        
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