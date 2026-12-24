% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 1 | Practical: 6

edge(a, b).
edge(a, c).
edge(b, d).
edge(c, e).
edge(d, f).
edge(e, f).

bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).
bfs_queue([[Curr|Rest]|Other], Goal, Path) :-
    findall([Next, Curr|Rest],
            (edge(Curr, Next), \+ member(Next, [Curr|Rest])),
            NextPaths),
    append(Other, NextPaths, NewQueue),
    bfs_queue(NewQueue, Goal, Path).

% Query:
% ?- bfs(a, f, P).