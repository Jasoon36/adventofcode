class Solution:
    '''
        Attempt at Day 5
    '''
    def __init__(self):
        self.year           = '2026'
        self.day            = '5'
        self.prod           = self.read('input.txt')
        self.test           = self.read('input_test.txt')
        self.part1TestAns   = 4268
        self.part2TestAns   = 35332647


    def read(self, filename: str) -> list:
        with open(f'./{self.year}/day{self.day}/{filename}') as f:
            input = [line.strip('\n') for line in f]

        return input
    

    def operateButton(self, input: str, button: str) -> str:

        if (first_char := button[0]).isdigit():
            try:
                a, b = button.split('->')
                return input.replace(a, b)
            except ValueError:
                return str(int(input + button))

        else:
            match first_char:
                case '*':
                    return str(int(input) * int(button[1:]))
                case '/':
                    return str(int(input) // int(button[1:]))
                case 'o':
                    return oct(int(input))[2:]
                case 'b':
                    if len(input) > 1:
                        return input[:-1]
                    else:
                        return '0'

    def anyButtonPress(self, numbers: set, buttons: list[str]) -> list[str]:
        
        results = set()

        for start_num in numbers:
            for button in buttons:
                results.add(self.operateButton(start_num, button))

        return results
    
    def part1(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod[0]
        else:
            input = self.test[0]

        buttons = [
            i[1:-1]
                for i
                in input.split(' ')
        ]

        seen_numbers = {'0'}
        new_numbers = seen_numbers # zeroth press
        
        for _ in range(3):
            if len(new_numbers) == 0:
                break

            after_press = self.anyButtonPress(new_numbers, buttons)

            new_numbers = after_press - seen_numbers
            seen_numbers |= after_press

        attempt = sum([int(num) for num in seen_numbers])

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



    def anyButtonPress2(self, numbers: set, buttons: list[str]) -> list[str]:
        
        results = set()

        for start_num in numbers:
            for button in buttons:
                if len(result := self.operateButton(start_num, button)) < 5:
                    results.add(result)

        return results
    
    def part2(self, realAttempt = False) -> int:

        if realAttempt:
            input = self.prod[0]
        else:
            input = self.test[0]

        buttons = [
            i[1:-1]
                for i
                in input.split(' ')
        ]

        seen_numbers = {'0'}
        new_numbers = seen_numbers # zeroth press
        
        while True:
            if len(new_numbers) == 0:
                break

            after_press = self.anyButtonPress2(new_numbers, buttons)

            new_numbers = after_press - seen_numbers
            seen_numbers |= after_press

        attempt = sum([int(num) for num in seen_numbers])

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