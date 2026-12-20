class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for op in operations:
            try:
                val = int(op)
                record.append(val)
            except ValueError:
                pass
            if op == '+':
                record.append(sum(record[-2:]))
            elif op == 'C':
                record.pop()
            elif op == 'D':
                record.append(2 * record[-1])
        return sum(record)
        