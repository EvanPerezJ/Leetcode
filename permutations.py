class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        resultado = []
        self.permutar([], nums, resultado)
        return resultado

    def permutar(self,camino, nums, resultado):
        if len(camino) == len(nums):
            resultado.append(camino[:])  # Copia del camino actual
            return

        for i in nums:
            if i in camino:
                continue

            camino.append(i)
            self.permutar(camino, nums, resultado)
            camino.pop()