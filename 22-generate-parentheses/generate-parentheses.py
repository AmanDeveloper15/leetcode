class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        temp=[]
        ans=[]
       
        def generate(left,right,n):
            if left + right == 2 * n:
               ans.append("".join(temp))
               return
            if left<n:
                 temp.append("(")
                 generate(left+1,right,n)
                 temp.pop()
            if right<left:
                temp.append(")")
                generate(left,right+1,n)
                temp.pop()
        generate(0, 0, n)

        return ans


        
        