def floyd_warshall(n,d):
    p={}
    for i in range(1,n+1):
        p[i]={}
        for j in range(1,n+1):
            if i!=j and d[i][j]!=float('inf'):
                p[i][j]=i
            else:
                p[i][j]=None
    for k in range(1,n+1):
        for i in range(1,n+1):
            if d[i][k]==float('inf'):continue
            for j in range(1,n+1):
                if d[k][j]==float('inf'):continue
                if d[i][k]+d[k][j]<d[i][j]:
                    d[i][j]=d[i][k]+d[k][j]
                    p[i][j]=p[k][j]
    neg_cycle=any(d[i][i] <0 for i in range(1,n+1))
    if(neg_cycle):
        print("\nNegative cycle exists")
    
    return d,p
 
def print_matrix(d):
    for i in range(1,n+1):
        print(d[i])

def find_path(p,s,e):
    if p[s][e] is None:
        print("No path")
        return "No path"
    path=[e]
    while e!=s:
        if p[s][e] is None:
            if len(path) == 1:
                return "No Path"
            path.append(s)
            break
        e=p[s][e]
        path.append(e)
    path.reverse()
    print(path)
    return None
                        



n=4
graph = {
    1: {1: 0,   2: 1,   3: float('inf'), 4: float('inf')},
    2: {1: float('inf'), 2: 0,   3: -2,  4: float('inf')},
    3: {1: -2,  2: float('inf'), 3: 0,   4: 2},
    4: {1: float('inf'), 2: float('inf'), 3: float('inf'), 4: 0}
}

graph,parent=floyd_warshall(n,graph)
print_matrix(graph)
print_matrix(parent)
find_path(parent,4,3)
find_path(parent,1,3)

