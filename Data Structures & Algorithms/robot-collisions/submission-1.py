class Solution:
    def survivedRobotsHealths(
        self,
        positions: list[int],
        healths: list[int],
        directions: str
    ) -> list[int]:

        indexMap = {}

        for i in range(len(positions)):
            indexMap[positions[i]] = i

        sortedPositions = sorted(positions)

        stack = []

        for pos in sortedPositions:
            i = indexMap[pos]

            if directions[i] == "R":
                stack.append(i)

            else:
                while stack and healths[i] > 0:
                    j = stack[-1]

                    if healths[j] > healths[i]:
                        healths[j] -= 1
                        healths[i] = 0

                    elif healths[j] < healths[i]:
                        healths[i] -= 1
                        healths[j] = 0
                        stack.pop()

                    else:
                        healths[j] = 0
                        healths[i] = 0
                        stack.pop()

        return [h for h in healths if h > 0]