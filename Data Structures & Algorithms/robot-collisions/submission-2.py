class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:

        n = len(positions)

        indices = sorted(range(n), key = lambda i:positions[i])

        stack = []

        for i in indices:

            if directions[i] == "R":
                stack.append(i)
            
            else:
                while stack and healths[i]>0:

                    j = stack[-1]

                    if healths[j] > healths[i]:
                        healths[j] -= 1
                        healths[i] = 0
                    
                    elif healths[j] < healths[i]:
                        healths[j] = 0
                        healths[i]-=1
                        stack.pop()

                    else:
                        healths[i]=0
                        healths[j]=0
                        stack.pop()

        return [health for health in healths if health > 0]
        
