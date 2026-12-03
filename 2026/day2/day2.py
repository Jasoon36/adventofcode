class Solution:
    '''
        Attempt at Day 2
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '2'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.test2          = self.read('input_test2.txt')
        self.test1Ans       = [16, 11, 30, 35]
        self.test2Ans       = [32, 33, 55, 103]
        self.part1TestAns   = 92
        self.part2TestAns   = 223


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input

    def distance_map_generator(self) -> dict:

        no_indigo = list('roygbv' + 'roygbv')

        self.distance_map = {
            (i, j) : no_indigo[no_indigo.index(i) + 1:].index(j) + 1
                for i in no_indigo
                for j in no_indigo
        }
    
    def solve1(self, line: str) -> int:

        lineAns = sum(
            self.distance_map[(i, j)]
                for i, j 
                in zip(list('r' + line)[:-1], list('r' + line)[1:])
        )

        return lineAns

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



    def solve2(self, line: str) -> int:

        counts = {element: list(line).count(element) for element in set(line)}

        waypoints = list('roygbvroygbvr')

        furthest_waypoints = {
            start : waypoints[(start_index:= waypoints.index(start))+6:start_index:-1]
                for start
                in waypoints[:6]
        }

        current_waypoint = 'r'
        distance = 0

        for _ in range(len(line)):
            for step, candidate_waypoint in enumerate(furthest_waypoints[current_waypoint]):
                if counts.get(candidate_waypoint, 0) > 0:
                    counts[candidate_waypoint] -= 1
                    distance += 6 - step
                    current_waypoint = candidate_waypoint
                    break

        return distance

    def testSolution2(self) -> bool:

        for line, ans in zip(self.test2, self.test2Ans):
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
            input = self.test2

        attempt = sum([self.solve2(line) for line in input])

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
a.distance_map_generator()
# a.testSolution1()
a.runPart1()
# a.testSolution2()
a.runPart2()