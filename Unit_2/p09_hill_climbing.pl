% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 2 | Practical: 9

% Maximize f(X) = -(X - 4)^2 + 16
f(X, Y) :- Y is -((X - 4) * (X - 4)) + 16.

hill_climb(X, BestX, BestY) :-
    f(X, Y),
    X1 is X + 1, f(X1, Y1),
    X2 is X - 1, f(X2, Y2),
    ( Y1 > Y, Y1 >= Y2 -> hill_climb(X1, BestX, BestY)
    ; Y2 > Y           -> hill_climb(X2, BestX, BestY)
    ; BestX = X, BestY = Y
    ).

% Query:
% ?- hill_climb(0, BestX, BestY).