class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        op={"/":0,"*":1,"-":2,"+":3}
        n=len(tokens)
        st=list()
        for i in range(n):
            if tokens[i] in op:
                operator=op[tokens[i]]
                if st:
                    first=st.pop()
                    second=st.pop()
                    if operator==0:
                        st.append(int(second/first))
                    elif operator==1:
                        st.append(second*first)
                    elif operator==2:
                        st.append(second-first)
                    elif operator==3:
                        st.append(second+first)
            else:
                val=int(tokens[i])
                st.append(val)
        return st[-1]
