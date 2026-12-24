% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 1 | Practical: 4

% class(Day, Time, Subject, Faculty, Room).
class(mon, '09:00', ai, dr_sharma, r101).
class(mon, '10:00', python, prof_verma, r102).
class(tue, '09:00', dsa, dr_gupta, r103).
class(wed, '11:00', ai, dr_sharma, r101).
class(thu, '10:00', stats, prof_singh, r104).

teaches(F, S) :- class(_, _, S, F, _).
room_for(S, R) :- class(_, _, S, _, R).
schedule_on(D, T, S, R) :- class(D, T, S, _, R).

% Queries:
% ?- teaches(dr_sharma, S).
% ?- room_for(python, R).
% ?- schedule_on(mon, T, S, R).