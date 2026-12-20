class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for op in operations:
            if op.startswith('-') or op.isdigit():
                record.append(int(op))
            elif op == '+':
                record.append(sum(record[-2:]))
            elif op == 'C':
                record.pop()
            elif op == 'D':
                record.append(2 * record[-1])
        return sum(record)
        