class Solution:
    '''
        Attempt at Day 1
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '1'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.test2Ans       = []
        self.part1TestAns   = 186276
        self.part2TestAns   = 193050


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input
    
    def part1(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test

        id_counts = {}

        for id_str in input:
            id_counts[id_str] = id_counts.get(id_str, 0) + 1

        id_counts = dict(sorted(id_counts.items(), key=lambda item: item[1], reverse=True))
        
        attempt = 1
        for common_id in list(id_counts.keys())[:3]:
            attempt *= int(common_id)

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



    def solve2(self, line: str) -> int:

        lineAns = 0

        return lineAns

    def testSolution2(self) -> bool:

        for line, ans in zip(self.test, self.test2Ans):
            try:
                attempt = self.solve2(line)
                assert attempt == ans
            except AssertionError as e:
                e.add_note(f'{attempt} is not {ans} for input\n{line}')
                raise e
        
        print('keep going')
        return True
    
    def part2(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test

        id_counts = {}

        for id_str in input:
            id_counts[id_str] = id_counts.get(id_str, 0) + 1

        id_counts = dict(sorted(id_counts.items(), key=lambda item: item[1]))
        
        attempt = 1
        for common_id in list(id_counts.keys())[:3]:
            attempt *= int(common_id)

        return attempt
        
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