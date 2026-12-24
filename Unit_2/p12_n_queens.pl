% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 2 | Practical: 12

n_queens(N, Qs) :-
    numlist(1, N, Domain),
    permutation(Domain, Qs),
    safe(Qs).

safe([]).
safe([Q|Rest]) :-
    no_attack(Q, Rest, 1),
    safe(Rest).

no_attack(_, [], _).
no_attack(Q, [Q1|Rest], D) :-
    Q1 =\= Q + D,
    Q1 =\= Q - D,
    D1 is D + 1,
    no_attack(Q, Rest, D1).

% Query:
% ?- n_queens(4, Qs).