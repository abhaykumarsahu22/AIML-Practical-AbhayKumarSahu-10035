% Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 1 | Practical: 5

marks(rahul, 92).
marks(neha, 78).
marks(amit, 65).
marks(rohan, 35).

classify(Name, topper) :- marks(Name, M), M >= 85.
classify(Name, average) :- marks(Name, M), M >= 40, M < 85.
classify(Name, fail) :- marks(Name, M), M < 40.

% Queries:
% ?- classify(rahul, C).
% ?- classify(X, fail).