% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 2 | Practical: 8

edge(a, b, 2). edge(a, c, 4).
edge(b, d, 3). edge(c, d, 1).
edge(d, e, 2). edge(c, e, 5).

h(a, 5). h(b, 4). h(c, 3).
h(d, 2). h(e, 0).

astar(Start, Goal, Path, Cost) :-
    h(Start, H),
    astar_search([H-0-[Start]], Goal, Rev, Cost),
    reverse(Rev, Path).

astar_search([_-G-[Goal|Rest]|_], Goal, [Goal|Rest], G).
astar_search([_-G-[Curr|Rest]|Open], Goal, Path, Cost) :-
    findall(F-G1-[N, Curr|Rest],
            (edge(Curr, N, C), \+ member(N, [Curr|Rest]),
             G1 is G + C, h(N, H), F is G1 + H),
            Next),
    append(Open, Next, All),
    keysort(All, Sorted),
    astar_search(Sorted, Goal, Path, Cost).

% Query:
% ?- astar(a, e, P, C).