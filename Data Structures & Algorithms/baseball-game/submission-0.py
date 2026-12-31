class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []

        for operation in operations:
            if operation == '+':
                score.append(int(score[-1]) + int(score[-2]))
            elif operation == 'D':
                score.append(int(score[-1]) * 2)
            elif operation == 'C':
                score.pop()
            else:
                score.append(int(operation))
        

        return sum(score)











    """
    integer (x) -> Add int to the stack
    '+' -> add the two prev numbers together and record the new score
    'D' -> double the prev score and record the new score
    'C' -> remove the prev score

    return the SUM of the stack
    """    