% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 1 | Practical: 2

add(A, B, R) :- R is A + B.
sub(A, B, R) :- R is A - B.
mul(A, B, R) :- R is A * B.
div(A, B, R) :- B \= 0, R is A / B.

fact(0, 1).
fact(N, F) :-
    N > 0,
    N1 is N - 1,
    fact(N1, F1),
    F is N * F1.

fib(0, 0).
fib(1, 1).
fib(N, F) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fib(N1, F1),
    fib(N2, F2),
    F is F1 + F2.

% Queries:
% ?- add(5, 3, R).
% ?- fact(5, F).
% ?- fib(6, F).