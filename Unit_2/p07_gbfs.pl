% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 2 | Practical: 7

edge(a, b). edge(a, c).
edge(b, d). edge(c, e).
edge(d, f). edge(e, f).

h(a, 5). h(b, 3). h(c, 4).
h(d, 2). h(e, 1). h(f, 0).

gbfs(Start, Goal, Path) :-
    gbfs_search([Start], Goal, Rev),
    reverse(Rev, Path).

gbfs_search([Goal|Rest], Goal, [Goal|Rest]).
gbfs_search([Curr|Rest], Goal, Path) :-
    findall(H-N, (edge(Curr, N), \+ member(N, [Curr|Rest]), h(N, H)), Pairs),
    keysort(Pairs, [_-Best|_]),
    gbfs_search([Best, Curr|Rest], Goal, Path).

% Query:
% ?- gbfs(a, f, P).