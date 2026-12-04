class Solution:
    '''
        Attempt at Day 4
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '4'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.test2          = self.read('input_test2.txt')
        self.test1Ans       = [3,2,5,4,1,1]
        self.part1TestAns   = 16
        self.part2TestAns   = 16


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input
    
        
    def solve1(self, line: str) -> int:

        colours = list(line)
        instructions = 1

        while instructions <= len(line):
            
            valid = True

            for i in range(instructions):
                reprint = {
                    char
                        for char
                        in colours[i::instructions]
                        if char != '?'
                }

                if len(reprint) > 1:
                # if reprint not in valid_set:
                    valid = False
                    break

            if valid:
                return instructions
            
            instructions += 1
        
        return instructions

    def testSolution1(self) -> bool:

        for line, ans in zip(self.test, self.test1Ans):
            try:
                attempt = self.solve1(line)
                assert attempt == ans
            except AssertionError as e:
                e.add_note(f'{attempt} is not {ans} for input\n{line}')
                raise e
        
        print('keep going')
        return True
    
    def part1(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test

        attempt = sum([self.solve1(line) for line in input])

        return attempt
        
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

        very_long_barcode = ''.join(input)

        return self.solve1(very_long_barcode)
        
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
a.testSolution1()
a.runPart1()
a.runPart2()