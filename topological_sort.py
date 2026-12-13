from collections import deque

def find_indegree(n,graph):
    indegree=[0]*(n+1)
    for i in graph:
        for j in graph[i]:indegree[j]+=1
        
    print(indegree[1:])
    return indegree


def topological_sort(indegree,graph,n):
    q=deque()
    for i in range(1,n+1):
        if indegree[i]==0:
            q.append(i)
            
    topo=[]
    while q:
        u=q.popleft()
        topo.append(u)
        
        for j in graph[u]:
            indegree[j]-=1
            
            if indegree[j] == 0:
                q.append(j)
    print("Topological Order:")
    print(topo)





graph = {
    1:[2,3],
    2:[4],
    3:[4],
    4:[],
    5:[]
}
n=5

indegree=find_indegree(n,graph)
topological_sort(indegree,graph,n)
