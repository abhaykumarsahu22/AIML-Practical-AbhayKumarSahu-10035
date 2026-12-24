% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 2 | Practical: 10

f(X, Y) :- Y is -((X - 4) * (X - 4)) + 16.

sa(X, T, BestX, BestY) :-
    T =< 0.1, !,
    BestX = X, f(X, BestY).
sa(X, T, BestX, BestY) :-
    f(X, Y),
    random_member(Step, [-1, 1]),
    NX is X + Step,
    f(NX, NY),
    D is NY - Y,
    ( D > 0 ->
        NextX = NX
    ;
        random(R),
        Prob is exp(D / T),
        (R < Prob -> NextX = NX ; NextX = X)
    ),
    NT is T * 0.9,
    sa(NextX, NT, BestX, BestY).

% Query:
% ?- sa(0, 10.0, BestX, BestY).