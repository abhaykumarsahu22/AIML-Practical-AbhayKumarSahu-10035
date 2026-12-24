% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 2 | Practical: 11

color(red).
color(green).
color(blue).

map_color(A, B, C, D) :-
    color(A), color(B), color(C), color(D),
    A \= B, A \= C, B \= C, B \= D, C \= D.

% Query:
% ?- map_color(A, B, C, D).