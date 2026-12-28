from collections import deque

class Solution:
    def findMinStep(self, board: str, hand: str) -> int:
        def clean(s: str) -> str:
            """Repeatedly remove groups of 3+ consecutive identical balls."""
            stack = []  # list of [char, count]
            for ch in s:
                if stack and stack[-1][0] == ch:
                    stack[-1][1] += 1
                else:
                    if stack and stack[-1][1] >= 3:
                        stack.pop()
                    if stack and stack[-1][0] == ch:
                        stack[-1][1] += 1
                    else:
                        stack.append([ch, 1])
            if stack and stack[-1][1] >= 3:
                stack.pop()
            return "".join(ch * cnt for ch, cnt in stack)

        # Sort hand so duplicate colors are adjacent and easy to deduplicate
        sorted_hand = "".join(sorted(hand))
        queue = deque([(board, sorted_hand, 0)])
        visited = {(board, sorted_hand)}

        while queue:
            curr_board, curr_hand, step = queue.popleft()

            for i in range(len(curr_board)):
                for j in range(len(curr_hand)):
                    # 1. Skip duplicate colors in hand for this turn
                    if j > 0 and curr_hand[j] == curr_hand[j - 1]:
                        continue

                    # 2. Skip inserting right after the same color (produces identical board)
                    if i > 0 and curr_board[i - 1] == curr_hand[j]:
                        continue

                    # 3. Only try meaningful positions:
                    #    - matching the current ball (curr_board[i] == curr_hand[j])
                    #    - splitting two identical adjacent balls of a different color
                    pick = False
                    if curr_board[i] == curr_hand[j]:
                        pick = True
                    elif i > 0 and curr_board[i - 1] == curr_board[i] and curr_board[i] != curr_hand[j]:
                        pick = True

                    if pick:
                        new_board = clean(
                            curr_board[:i] + curr_hand[j] + curr_board[i:]
                        )
                        if not new_board:
                            return step + 1

                        new_hand = curr_hand[:j] + curr_hand[j + 1:]
                        state = (new_board, new_hand)
                        if state not in visited:
                            visited.add(state)
                            queue.append((new_board, new_hand, step + 1))

        return -1