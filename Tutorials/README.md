# Intro to AI/ML — Tutorials (1 to 15)

- **Name:** Abhay Kumar Sahu
- **ERP / Roll No:** RU-25-10035
- **Course:** B.Tech CSE (AI) — 3rd Semester

---

## Unit 1: Introduction to AI and Intelligent Agents

### Tutorial 1: 3 Real-World AI Applications & Classification
1. **Google Maps Navigation:** Narrow AI (ANI) — built only for routing and traffic prediction.
2. **YouTube / Netflix Recommendation System:** Narrow AI (ANI) — predicts user preferences from viewing history.
3. **Spam Filter in Gmail:** Narrow AI (ANI) — classifies emails as spam or not spam.
*(Note: General AI / AGI and Super AI / ASI are theoretical today; all deployed real-world systems are Narrow AI.)*

### Tutorial 2: PEAS Description & Agent Type
**1. Automated Taxi Driver**
- **Performance Measure:** Safe trip, fast arrival, legal driving, passenger comfort, fuel efficiency.
- **Environment:** Roads, traffic, pedestrians, weather, traffic signals.
- **Actuators:** Steering wheel, accelerator, brake, horn, turn signals.
- **Sensors:** Cameras, LiDAR, radar, GPS, speedometer, microphone.
- **Agent Type:** Goal-based / Utility-based agent (model-based).

**2. Medical Diagnosis System**
- **Performance Measure:** Healthy patient, accurate diagnosis, minimized cost and risk.
- **Environment:** Patient, hospital, medical staff, lab reports.
- **Actuators:** Display screen (diagnosis, test requests, treatment suggestions).
- **Sensors:** Keyboard/UI input (symptoms, lab results, medical history).
- **Agent Type:** Utility-based / Knowledge-based agent.

### Tutorial 3: Environment Properties & 8-Puzzle State Space
**1. Environment Classification**
- **Chess (with clock):** Fully observable, Deterministic, Static (with discrete turns), Discrete, Multi-agent.
- **Automated Taxi Driving:** Partially observable, Stochastic, Dynamic, Continuous, Multi-agent.
- **Crossword Puzzle:** Fully observable, Deterministic, Static, Discrete, Single-agent.

**2. 8-Puzzle State Space**
- **State:** A 3×3 grid configuration of tiles `1–8` and one blank `0` (total `9! = 362,880` states, half reachable).
- **Initial State:** Starting tile arrangement.
- **Actions:** Move blank `Up`, `Down`, `Left`, `Right`.
- **Goal State:** Ordered tiles `[[1,2,3],[4,5,6],[7,8,0]]`.

---

## Unit 2: Problem Solving and Searching

### Tutorial 4: Manhattan Distance & Greedy Best-First Search (8-Puzzle)
**Formula:** $h(n) = \sum |x_{curr} - x_{goal}| + |y_{curr} - y_{goal}|$

Example initial state vs Goal `[[1,2,3],[4,5,6],[7,8,0]]`:
- Initial: `[[1,2,3],[4,0,6],[7,5,8]]`
- Misplaced tiles: `5` is at `(2,1)` (goal `(1,1)` → dist 1), `8` is at `(2,2)` (goal `(2,1)` → dist 1).
- **Total Manhattan Distance:** $h = 1 + 1 = 2$.
- **Greedy Best-First Trace:** Expand node with smallest $h$:
  1. Move `5` up → `[[1,2,3],[4,5,6],[7,0,8]]` ($h = 1$)
  2. Move `8` left → `[[1,2,3],[4,5,6],[7,8,0]]` ($h = 0$, Goal reached).

### Tutorial 5: Hill-Climbing Trace & Local Maxima
Suppose state values along a path are: `A(2) → B(5) → C(7) → D(4) → E(10)`.
- Start at `A(2)` → neighbor `B(5)` is better → move to `B`.
- At `B(5)` → neighbor `C(7)` is better → move to `C`.
- At `C(7)` → neighbors `B(5)` and `D(4)` are both lower → **algorithm stops at `C(7)`**.
- **Problem:** `C(7)` is a **local maximum**; Hill Climbing gets stuck and misses the global maximum `E(10)`.

### Tutorial 6: Map-Coloring CSP Formulation & Backtracking
- **Variables:** Regions `{A, B, C, D}`
- **Domains:** `{Red, Green, Blue}` for each variable
- **Constraints:** Adjacent regions cannot share the same color: `A≠B, A≠C, B≠C, B≠D, C≠D`.
- **Backtracking Trace:**
  1. `A = Red`
  2. `B = Green` (`≠ A`)
  3. `C = Blue` (`≠ A, B`)
  4. `D = Red` (`≠ B, C`) → **Valid solution found!**

---

## Unit 3: Knowledge Representation and Reasoning

### Tutorial 7: English Sentences to Logic
1. "It is raining and cold." → `R ∧ C`
2. "If it rains, the ground gets wet." → `R → W`
3. "All students study." → `∀x (Student(x) → Studies(x))`
4. "Some birds can fly." → `∃x (Bird(x) ∧ CanFly(x))`
5. "John likes Mary." → `Likes(John, Mary)`

### Tutorial 8: Resolution Refutation Proof
**Given:** `1. P → Q` (CNF: `~P ∨ Q`), `2. P`. **Prove:** `Q`.
1. Negate goal: `~Q`
2. Resolve `(~P ∨ Q)` and `P` → `Q`
3. Resolve `Q` and `~Q` → **`□` (Empty clause / Contradiction)**
4. Therefore, `Q` is proved.

### Tutorial 9: 5 IF-THEN Rules for Car Trouble Diagnosis
1. **IF** engine does not start **AND** lights are dim **THEN** battery is weak/dead.
2. **IF** engine cranks **AND** fuel gauge is empty **THEN** out of fuel.
3. **IF** engine temperature is high **AND** coolant is low **THEN** cooling system leak/overheating.
4. **IF** brakes squeak **AND** braking distance increases **THEN** brake pads are worn out.
5. **IF** steering pulls to one side **THEN** check tire pressure or wheel alignment.

---

## Unit 4: Reasoning Under Uncertainty and Game Playing

### Tutorial 10: Bayes' Theorem (Diagnostic Scenario)
- Given: $P(D) = 0.01$, $P(+|D) = 0.99$, $P(+|\neg D) = 0.05$.
- **Total Probability:** $P(+) = (0.99)(0.01) + (0.05)(0.99) = 0.0099 + 0.0495 = 0.0594$.
- **Posterior Probability:**
  $$P(D|+) = \frac{0.99 \times 0.01}{0.0594} = \frac{0.0099}{0.0594} \approx 0.1667\ (16.67\%)$$

### Tutorial 11: 2-Level Tic-Tac-Toe Game Tree
- **Root (Level 0, MAX = X):** Board has 2 empty squares (say positions `a` and `b`).
- **Level 1 (MIN = O):** X tries `a` (leads to board `S1`) or `b` (leads to board `S2`).
- **Level 2 (Leaf):** O fills the last square. Suppose `S1` gives `X` a win (`+1`) and `S2` gives a draw (`0`).
- **Optimal Move:** X picks move `a` (`+1`) over `b` (`0`).

### Tutorial 12: Min-Max & Alpha-Beta Pruning Trace
For leaf utilities `[3, 5, 6, 9, 1, 2, 0, -1]` (MAX root, MIN level 1, MAX level 2):
- Left subtree evaluates `min(max(3,5), max(6,9)) = min(5, 9) = 5` → root `α = 5`.
- Right subtree evaluates first child `max(1, 2) = 2` → MIN node sets `β = 2`.
- Since `β (2) ≤ α (5)`, **remaining branch `(0, -1)` is pruned** without visiting it.
- **Final Optimal Value at Root:** `5`.

---

## Unit 5: Fundamentals of Machine Learning and AI Ethics

### Tutorial 13: Learning Paradigms & Preprocessing Steps
**1. Learning Types:**
- House price prediction → **Supervised Learning (Regression)**
- Spam vs. not-spam email → **Supervised Learning (Classification)**
- Customer segmentation → **Unsupervised Learning (Clustering)**
- Self-driving car / game-playing agent → **Reinforcement Learning**

**2. Preprocessing Steps for a Dirty Dataset:**
1. Remove duplicate rows.
2. Handle missing values (impute mean/median/mode or drop).
3. Fix outliers and inconsistent text formatting.
4. Encode categorical variables and scale numerical features.

### Tutorial 14: Confusion Matrix Metrics
Given: `TP = 40, TN = 45, FP = 10, FN = 5` (Total = `100`):
- **Accuracy:** $(40 + 45) / 100 = 0.85\ (85\%)$
- **Precision:** $40 / (40 + 10) = 0.80\ (80\%)$
- **Recall:** $40 / (40 + 5) = 0.889\ (88.9\%)$
- **F1-Score:** $2 \times \frac{0.80 \times 0.889}{0.80 + 0.889} \approx 0.842\ (84.2\%)$

### Tutorial 15: AI Ethics in Facial Recognition
- **Ethical Issue:** **Algorithmic Bias & Privacy Violation** — higher false-positive rates for darker-skinned individuals or women, and unauthorized mass surveillance without consent.
- **Mitigation Strategy:** Train and audit models on diverse, balanced datasets; enforce strict consent/data-protection policies; and require human-in-the-loop review before high-stakes decisions.