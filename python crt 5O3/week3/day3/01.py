def solve(i,com):
    if i==len(st):
        res.append(com)
        return
    for k in d[st[i]]:
        com=com+k
        solve(i+1,com)
        com=com[:i]

st=input()
d = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz"
}

res=[]
com=""
solve(0,com)
print(res)