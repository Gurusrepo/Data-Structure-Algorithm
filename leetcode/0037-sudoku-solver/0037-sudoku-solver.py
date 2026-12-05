
class Solution(object):
    def solveSudoku(self, board):

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    empty.append((r, c))
                else:
                    num = board[r][c]
                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[(r // 3) * 3 + c // 3].add(num)

        digits = set(map(str, range(1, 10)))

        def backtrack(pos):

            if pos == len(empty):
                return True

            best = pos
            min_count = 10

            # Find the cell with minimum candidates
            for i in range(pos, len(empty)):
                r, c = empty[i]
                b = (r // 3) * 3 + c // 3

                candidates = digits - rows[r] - cols[c] - boxes[b]

                if len(candidates) < min_count:
                    min_count = len(candidates)
                    best = i

                if min_count == 0:
                    return False

                if min_count == 1:
                    break

            empty[pos], empty[best] = empty[best], empty[pos]

            r, c = empty[pos]
            b = (r // 3) * 3 + c // 3

            candidates = digits - rows[r] - cols[c] - boxes[b]

            for num in candidates:

                board[r][c] = num
                rows[r].add(num)
                cols[c].add(num)
                boxes[b].add(num)

                if backtrack(pos + 1):
                    return True

                board[r][c] = "."
                rows[r].remove(num)
                cols[c].remove(num)
                boxes[b].remove(num)

            empty[pos], empty[best] = empty[best], empty[pos]

            return False

        backtrack(0)
