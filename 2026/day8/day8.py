class Solution:
    '''
        Attempt at Day 8
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '8'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.part1TestAns   = 'dceacbed'
        self.part2TestAns   = 'dceacbed'


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input
    
    def part1(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod
        else:
            input = self.test

        seed = input[0].split(': ')[1]
        start = int(input[1].split(': ')[1])
        length = int(input[2].split(': ')[1])

        cursor = 1
        triangle_number = 0

        while len(seed) < start + length:
            seed += (extension := seed[cursor-1:2*cursor-1][::-1])
            print('  ' * (60-cursor) + extension, cursor, triangle_number, sep='\t')
            triangle_number += cursor
            cursor += 1

        return seed[start-1:start+length-1]
        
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

        seed = input[0].split(': ')[1]
        start = int(input[1].split(': ')[1])
        length = int(input[2].split(': ')[1])

        total_length = start + length
        max_triangluar_number = ((1 + 8 * total_length) ** 0.5 - 1) // 2
        initial_seed_length = len(seed)
        cursor = 1
        triangle_number = len(seed)

        while len(seed) - initial_seed_length < max_triangluar_number*2:
            seed += (extension := seed[cursor-1:2*cursor-1][::-1])
            triangle_number += cursor
            print('  ' * (60-cursor) + extension, cursor, triangle_number, len(seed), sep='\t')
            cursor += 1

        # print(10000000 * 10000000)

        print(seed[initial_seed_length + int(max_triangluar_number - 1)*2])

        for cur in range(cursor):
            print(seed[cur-1:2*cur-1][::-1])


        return seed[start-1:start+length-1]
        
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