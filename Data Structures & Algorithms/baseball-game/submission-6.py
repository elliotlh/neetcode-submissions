class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for op in operations:
            if op == '+':
                record.append(sum(record[-2:]))
            elif op == 'C':
                record.pop()
            elif op == 'D':
                record.append(2 * record[-1])
            else:
                try:
                    record.append(int(op))
                except ValueError:
                    pass
        return sum(record)
        