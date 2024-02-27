SCHEDULE 12

PERFORMANCE OF THE ACAS II COLLISION AVOIDANCE LOGIC
1.
CONDITIONS UNDER WHICH THE REQUIREMENTS APPLY
(1)  The following assumed conditions shall apply to the performance requirements specified in
paragraph 2. and paragraph 3. of this schedule.
(a)
range and bearing measurements and an altitude report are available for
the intruder each cycle as long as it is within 14 NM, but not when the
range exceeds 14 NM;
(b)
the errors in the range and bearing measurements conform to standard
range and bearing error models;
(c)
the intruder’s altitude reports, which are its Mode C replies, are expressed
in 100 ft quanta;
(d)
an altitude measurement that has not been quantised and is expressed with
a precision of 1 ft or better is available for own aircraft;
(e)
errors in the altitude measurements for both aircraft are constant
throughout any particular encounter;
(f)
the errors in the altitude measurements for both aircraft conform to a
standard altimetry error model;
(g)
the pilot responses to RAs conform to a standard pilot model;
(h)
the aircraft operate in an airspace in which close encounters, including
those in which ACAS generates an RA, conform to a standard encounter
model;
(i)
ACAS-equipped aircraft are not limited in their ability to perform the
manoeuvres required by their RAs; and
(j)
as specified in Sub-paragraph 1.(8).
(i)
the intruder involved in each encounter is not equipped; or
(ii) the intruder is ACAS-equipped but follows a trajectory identical to
that in the unequipped encounter; or
(iii) the intruder is equipped with an ACAS having a collision avoidance
logic identical to that of own ACAS.

Note.— The phrase “altitude measurement” refers to a measurement by an altimeter
prior to any quantization.
(2)
The performance of the collision avoidance logic shall not degrade abruptly as the
statistical distribution of the altitude errors or the statistical distributions of the various
parameters that characterize the standard encounter model or the response of pilots to the
advisories are varied, when surveillance reports are not available on every cycle or when the
quantisation of the altitude measurements for the intruder is varied or the altitude measurements
for own aircraft are quantised.
(3)
STANDARD RANGE ERROR MODEL
The errors in the simulated range measurements shall be taken from a Normal distribution with
mean 0 ft and standard deviation 50 ft.
(4)
STANDARD BEARING ERROR MODEL
The errors in the simulated bearing measurements shall be taken from a Normal distribution
with mean 0.0 degrees and standard deviation 10.0 degrees.
(5)
STANDARD ALTIMETRY ERROR MODEL
(a)
The errors in the simulated altitude measurements shall be assumed to be distributed as
a Laplacian distribution with zero mean having probability density

(b)
The parameter λ required for the definition of the statistical distribution of
altimeter error for each aircraft shall have one of two values, λ1 and λ2, which
depend on the altitude layer of the encounter as follows:

Layer
1
2
3
4
5
6
m
ft
m
ft
m
ft
m
ft
m
ft
m
ft
λ1
10
35
11
38
13
43
17
58
22
72
28
94
λ2
18
60
18
60
21
69
26
87
30
101
30
101
(c)
For an aircraft equipped with ACAS the value of λ shall be λ1.

(d)
For aircraft not equipped with ACAS, the value of λ shall be
selected randomly using the following probabilities:

Layer
1
2
3
4
5
6
Prob(λ1)
0.391
0.320
0.345
0.610
0.610
0.610
Prob(λ2)
0.609
0.680
0.655
0.390
0.390
0.390

(6)
STANDARD PILOT MODEL
The standard pilot model used in the assessment of the performance of the collision avoidance
logic shall be that:
(a)
any RA is complied with by accelerating to the required rate (if necessary) after
an appropriate delay;
(b)
when the aircraft’s current rate is the same as its original rate and the original rate
complies with the RA, the aircraft continues at its original rate, which is not necessarily
constant due to the possibility of acceleration in the original trajectory;
(c)
when the aircraft is complying with the RA, its current rate is the same as the
original rate and the original rate changes and consequently becomes inconsistent
with the RA, the aircraft continues to comply with the RA;
(d)
when an initial RA requires a change in altitude rate, the aircraft responds with an
acceleration of 0.25 g after a delay of 5 s from the display of the RA;
(e)
when an RA is modified and the original rate complies with the modified RA, the
aircraft returns to its original rate (if necessary) with the acceleration specified in g)
after the delay specified in h);
(f)
when an RA is modified and the original rate does not comply with the modified RA,
the aircraft responds to comply with the RA with the acceleration specified in g) after
the delay specified in h);
(g)
the acceleration used when an RA is modified is 0.25 g unless the modified RA is a
reversed sense RA or an increased rate RA in which case the acceleration is 0.35
g;
(h)
the delay used when an RA is modified is 2.5 s unless this results in the acceleration
starting earlier than 5 s from the initial RA in which case the acceleration starts 5 s
from the initial RA; and

(i)
when an RA is cancelled, the aircraft returns to its original rate (if necessary) with
an acceleration of 0.25 g after a delay of 2.5 s.
(7)
STANDARD ENCOUNTER MODEL
(a)
ELEMENTS OF THE STANDARD ENCOUNTER MODEL
(i)
In order to calculate the effect of ACAS on the risk of collision and the
compatibility of ACAS with air traffic management (ATM), sets of
encounters shall be created for each of:
(a)
the two aircraft address orderings;
(b)
the six altitude layers;
(c)
nineteen encounter classes; and
(d)
nine or ten vmd bins as specified in sub paragraph 1(7)(b)(iv).
The results for these sets shall be combined using the relative weightings given
in sub paragraph 1.(7)(b).
(aa) Each set of encounters shall contain at least 500
independent, randomly generated encounters.
(bb) The two aircraft trajectories in each encounter shall be constructed
with the following randomly selected characteristics:
(a)
in the vertical plane:
(i)
a vmd from within the appropriate vmdbin;
(ii)
a vertical rate for each aircraft at the beginning
of the encounter window, ż1, and at the end of
the encounter window, ż2;
(iii)
a vertical acceleration; and
(iv)
a start time for the vertical
acceleration; and
(b)
and in the horizontal plane:
(i)
an hmd;
(ii)
an approach angle;
(iii)
a speed for each aircraft at closest approach;

(iv)
a decision for each aircraft whether or not it turns;
(v)
the turn extent; the bank angle; and the turn end
time;
(vi)
a decision for each aircraft whether or not its
speed changes; and
(vii)
the magnitude of the speed change.
Note.— It is possible for the selections made for the various characteristics of an
encounter to be irreconcilable. When this occurs, the problem can be resolved by
discarding either the selection for a particular characteristic or the whole
encounter, as most appropriate.
(cc) Two models shall be used for the statistical distribution of hmd. For
calculations of the effect of ACAS on the risk of collision, hmd shall
be constrained to be less than 500 ft. For calculations of the
compatibility of ACAS with ATM, hmd shall be selected from a
larger range of values.
Note.— Sub paragraphs 1.(7)(b) and (c) specify vertical characteristics for the aircraft
trajectories in the standard encounter model that depend on whether the hmd is
constrained to be small (“for calculating risk ratio”) or can take larger values (“for
ATM compatibility”). Otherwise, the characteristics of the encounters in the vertical
and horizontal planes are independent.
(c)
ENCOUNTER CLASSES AND WEIGHTS
(i)
Aircraft address. Each aircraft shall be equally likely to have the higher aircraft
address.
(ii)
Altitude layers. The relative weights of the altitude layers shall be as
follows:

Layer
1
2
3
4
5
6
Prob(layer)
0.13
0.25
0.32
0.22
0.07
0.01
(iii)
Encounter classes
(ba) The encounters shall be classified according to whether the aircraft are
level (L) or transitioning (T) at the beginning (before tca) and end (after

tca) of the encounter window and whether or not the encounter is crossing,
as follows:

 (bb) The relative weights of the encounter classes shall depend on layer as
follows:

(iv)
vmd bins
(aa) The vmd of each encounter shall be taken from one of ten vmd bins for
the non-crossing encounter classes, and from one of nine or ten vmd
bins for the crossing encounter classes. Each vmd bin shall have an
extent of 100 ft for calculating risk ratio, or an extent of 200 ft for
calculating compatibility with ATM. The maximum vmd shall be 1
000 ft for calculating risk ratio, and 2 000 ft otherwise.
 (bb) For non-crossing encounter classes, the relative weights of the
vmd bins shall be as follows:
Class
Aircraft No. 1
Aircraft No. 2
Crossing
Before tca
After tca
Before tca
After tca

1
L
L
T
T
yes
2
L
L
L
T
yes
3
L
L
T
L
yes
4
T
T
T
T
yes
5
L
T
T
T
yes
6
T
T
T
L
yes
7
L
T
L
T
yes
8
L
T
T
L
yes
9
T
L
T
LL
yes
10
L
L
L
L
no
11
L
L
T
T
no
12
L
L
L
T
no
13
L
L
T
L
no
14
T
T
T
T
no
15
L
T
T
T
no
16
T
T
T
L
no
17
L
T
L
T
no
18
L
T
T
L
no
19
T
L
T
L
no

Note.— The weights for the vmd bins do not sum to 1.0. The weights specified are
based on an analysis of encounters captured in ATC ground radar data. The missing
proportion reflects the fact that the encounters captured included some with vmd
exceeding the maximum vmd in the model.
(cc)
For the crossing classes, the relative weights of the vmd bins
shall be as follows:

Vmd bin
For calculating risk ratio
For ATM compatibility
Class
For calculating risk ratio
For ATM compatibility
Layer 1-3
Layer 4-6
Layer 1-3
Layer 4-6
1
0.00502
0.00319
0.06789
0.07802
2
0.00030
0.00018
0.00408
0.00440
3
0.00049
0.00009
0.00664
0.00220
4
0.00355
0.0027
0.04798
0.6593
5
0.00059
0.00022
0.00791
0.00549
6
0.00074
0.00018
0.00995
0.00440
7
0.00002
0.00003
0.00026
0.00082
8
0.00006
0.00003
0.00077
0.00082
9
0.00006
0.00003
0.00077
0.00082
10
0.36846
0.10693
0.31801
0.09011
11
0.26939
0.41990
0.23252
0.35386
12
0.06476
0.02217
0.05590
0.01868
13
0.07127
0.22038
0.06151
0.18571
14
0.13219
0.08476
0.11409
0.07143
15
0.02750
0.02869
0.02374
0.02418
16
0.03578
0.06781
0.03088
0.05714
17
0.00296
0.00098
0.00255
0.00082
18
0.00503
0.00522
0.00434
0.00440
19
0.01183
0.03651
0.01021
0.03077
Vmd bin
For calculating risk ratio
For ATM compatibility
1
0.013
0.128
2
0.026
0.135
3
0.035
0.209
4
0.065
0.171
5
0.100
0.160
6
0.161
0.092
7
0.113
0.043
8
0.091
0.025
9
0.104
0.014
10
0.091
0.009

0
0.064
2
0.026
0.144
3
0.036
0.224
4
0.066
0.183
5
0.102
0.171
6
0.164
0.098
7
0.115
0.046
8
0.093
0.027
9
0.106
0.015
10
0.093
0.010
Note.— For the crossing classes, vmd must exceed 100 ft so that the encounter
qualifies as a crossing encounter. Thus, for the calculation of risk ratio there is no
vmd bin 1, and for calculations of the compatibility with ATM vmd bin 1 is limited to
[100 ft, 200 ft].
(d)
CHARACTERISTICS OF THE AIRCRAFT TRAJECTORIES IN THE
VERTICAL PLANE
(i)
vmd. The vmd for each encounter shall be selected randomly from a
distribution that is uniform in the interval covered by the appropriate vmd
bin.
(ii)
Vertical rate
(aa) For each aircraft in each encounter, either the vertical rate
shall be constant (ż) or the vertical trajectory shall be constructed
so that the vertical rate at tca – 35 s is ż1 and the vertical rate at
tca+ 5 s is ż2. Each vertical rate, ż, ż1 or ż2, shall be determined
by first selecting randomly an interval within which it lies and
then selecting the precise value from a distribution that is
uniform over the interval selected.
(bb) The intervals within which the vertical rates lie shall depend on
whether the aircraft is level, i.e. marked “L” in sub paragraph
1(7)(c)(iii)(ba),
or
transitioning, i.e. marked “T” in sub
paragraph 1(7)(c)(ii)(ba),, and shall be as follows:

L
T
[240ft/min, 400 ft/min]
[3200ft/min, 6000 ft/min]
[80ft/min, 240 ft/min]
[400ft/min, 3200 ft/min]

[-80ft/min, 80 ft/min]
[-400ft/min, 400 ft/min]
[-240ft/min, -80 ft/min]
[-3200ft/min, -400 ft/min]
[-400ft/min, -240 ft/min]
[-6000ft/min, -3200 ft/min]

 (cc)  For aircraft that are level over the entire encounter window, the
vertical rate ż shall be constant. The probabilities for the intervals
within
which ż lies
shall be as
follows:

(dd)
For
aircraft that
are
not
level
over
the
entire
encounter
window, the
intervals for
ż1 and ż2 shall be determined jointly by random selection using joint
probabilities that depend on altitude layer and on whether the
aircraft is transitioning at the beginning of the encounter window
(Rate-to-Level), at the end of the encounter window (Level-to-
Rate) or at both the beginning and the end (Rate-to-Rate). The joint
probabilities for the vertical rate intervals shall be as follows:
for aircraft with Rate-to-Level trajectories in layers 1 to 3,

for aircraft with Rate-to-Level trajectories in layers 4 to 6,
Ż(ft/min)
Prob(ż)
[240ft/min, 400 ft/min]
0.0382
[80ft/min, 240 ft/min]
0.0989
[-80ft/min, 80 ft/min]
0.7040
[-240ft/min, -80 ft/min]
0.1198
[-400ft/min, -240 ft/min]
0.0391

for aircraft with Rate-to-Rate trajectories in layers 1 to 3,

for aircraft with Rate-to-Rate trajectories in layers 4 to 6,

for aircraft with Rate-to-Rate trajectories in layers 1 to 3,

for aircraft with Rate-to-Rate trajectories in layers 4 to 6,

 (ee)  For a Rate-to-Rate track, if line |ż2 – ż1| < 566 ft/min then
the track shall be constructed with a constant rate equal to ż1.
(iii)
Vertical acceleration
(aa) Subject to (d)(ii)(ee) immediately above for aircraft that are not level
over the entire encounter window, the rate shall be constant and
equal to ż1 over at least the interval [tca – 40 s, tca– 35 s] at the
beginning of the encounter window, and shall be constant and
equal to ż2 over at least the interval [tca+ 5 s, tca+ 10 s] at the end
of the encounter window. The vertical acceleration shall be
constant in the intervening period.

 (bb)  The vertical acceleration
shall be modelled as follows:

where the parameter A is case-dependent as follows:

A(S-1)

Case
Layers 1-3
Layers 4-6
Rate -to-level
0.071
0.059
Level -to-Rate
0.089
0.075
Rate-to-Rate
0.083
0.072

and the error ε is selected randomly using the following probability density:

Where µ = 0.3 ft s -2
Note.— The sign of the acceleration
is determined by ż1 and ż2. An error ε that
reverses this sign must be rejected and the error reselected.
(i)
Acceleration start time. The acceleration start
time shall be distributed uniformly in the time
interval [tca– 35 s, tca– 5 s] and shall be such
that ż2 is achieved no later than tca+ 5 s.
(e)
CHARACTERISTICS OF THE AIRCRAFT TRAJECTORIES IN THE
HORIZONTAL PLANE
(i)
Horizontal miss distance
(aa) For calculations of the effect of ACAS on the risk of collision, hmd
shall be uniformly distributed in the range [0, 500 ft].
(bb) For calculations concerning the compatibility of ACAS with ATM,
hmd shall be distributed so that the values of hmd have the
following cumulative probabilities:

Cumulative probability
Cumulative probability
hmd(ft)
Layer 1-3
Layer 4-6
Hmd(ft)
Layer 1-3
Layer 4-6
0
0.000
0.000
17013
0.999

1215
0.152
0.125
18228
1.000
0.868
2430
0.306
0.195
19443
0.897
3646
0.482
0.260
20659
0.916
4860
0.631
0.322
21874
0.927
6076
0.754
0.398
23089
0.939
7921
0.859
0.469
24304
0.946

8506
0.919
0.558
25520
0.952
9722
0.954
0.624
26735
0.965
10937
0.972
0.692
27950
0.983
12152
0.982
0.753
29165
0.993
13367
0.993
0.801
30381
0.996
14582
0.998
0.821
31596
0.999
15798
0.999
0.848
1.000

(ii)
Approach angle. The cumulative distribution for the horizontal approach
angle shall be as follows:

Approach
a n g l e
(deg.)
Cumulative probability
Approach a
n g l e (deg.)
C u m u l a t i v e
probability
Layers 1-3
Layers 4-6
L a y e rs 1-3
Layers 4-6
0
0.00
0.00
100
0.38
0.28
10
0.14
0.05
110
0.43
0.31
20
0.17
0.06
120
0.49
0.35
30
0.18
0.08
130
0.55
0.43

0.19
0.08
140
0.62
0.50
50
0.21
0.10
150
0.71
0.59
60
0.23
0.13
160
0.79
0.66
70
0.25
0.14
170
0.88
0.79
80
0.28
0.19
180
1.00
1.00
90
0.32
0.22

(iii)
Aircraft speed. The cumulative distribution for each aircraft’s horizontal
G r o u n d
speed (kt)
Cumulative probability
G r o u n d
speed (kt)
C u m u l a t i v e
probability
Layers 1-3
Layers 4-6
Layers 1-3
Layers 4-6
45
0.000
325
0.977
0.528
50
0.005
350
0.988
0.602
75
0.024
0.000
375
0.997
0.692
100
0.139
0.005
400
0998
0.813
125
0.314
0.034
425
0.999
0.883
150
0.486
0.064
450
1.000
0.940
175
0.616
0.116
475
0.972
200
0.700
0.171
500
0.987
225
0.758
0.211
525
0.993
250
0.821
0.294
550
0.998
275
0.895
0.361
575
0.999
300
0.949
0.427
1.000

ground speed at closest approach shall be as follows:

(iv)
Horizontal manoeuvre probabilities. For each aircraft in each encounter,
the probability of a turn, the probability of a speed change given a turn,
and the probability of a speed change given no turn shall be as follows:

Layer
Prob(turn)
Prob (speed change) given
a turn
Prob (speed change
given a no turn)
1
0.31
0.20
0.5
2
0.29
0.20
0.25
3
0.22
0.10
0.15
4,5,6
0.16
0.05
0.10

 (aa)
Given a speed change, the probability of a speed increase shall be 0.5
and the probability of a speed decrease shall be 0.5.
(v)
Turn extent. The cumulative distribution for the extent of any turn shall
be as follows:

Turn extent (deg.)
Cumulative probability
Layers 1-3
Layers 4-6
15
0.00
0.00
30
0.43
0.58
60
0.75
0.90

0.88
0.97
120
0.95
0.99
150
0.98
1.00
180
0.99
210
1.00
(aa)
The direction of the turn shall be random, with the probability of
a left turn being 0.5 and the probability of a right turn being 0.5.
(vi)
Bank angle. An aircraft’s bank angle during a turn shall not be less than 15
degrees. The probability that it equals 15 degrees shall be 0.79 in layers 1-3
and 0.54 in layers 4-5. The cumulative distribution for larger bank angles
shall be follows:

Bank angle (deg.)
Cumulative probability
Layers 1-3
Layers 4-6
15
0.79
0.54
25
0.96
0.82
35
0.99
0.98
50
1.00
1.00
Turn end time. The cumulative distribution for each aircraft’s turn end time shall be as follows:

Turn end time
(seconds before tca)
Cumulative probability
Layers 1-3
Layers 4-6
0
0.42
0.28
5
0.64
0.65
10
0.77
0.76
15
0.86
0.85
20
0.92
0.94
25
0.98
0.99

30
1.00
1.00
(vii)
Speed change. A constant acceleration or deceleration shall be randomly
selected for each aircraft performing a speed change in a given encounter,
and shall be applied for the duration of the encounter. Accelerations shall be
uniformly distributed between 2 kt/s and 6 kt/s. Decelerations shall be
uniformly distributed between 1 kt/s and 3 kt/s.
(8)
ACAS EQUIPAGE OF THE INTRUDER
The performance requirements specified in Paragraphs 2. and 3. of this schedule each apply
to three distinct situations in which the following conditions concerning the intruder’s ACAS
and trajectory shall apply:
(a)
where the intruder involved in each encounter is not equipped, it follows a
trajectory identical to that which it follows when own aircraft is not equipped;

(b)
where the intruder is ACAS-equipped but follows a trajectory identical to that in
the unequipped encounter:
(i)
it follows the identical trajectory regardless of whether or not there is an
RA;
(ii)
the intruder ACAS generates an RA and transmits an RAC that is received
immediately after any RA is first announced to the pilot of own aircraft;
(iii)
the sense of the RAC generated by the intruder ACAS and transmitted to
own aircraft is opposite to the sense of the first RAC selected and
transmitted to the intruder by own aircraft;
(iv)
the RAC transmitted by the intruder is received by own aircraft; and
(v)
the requirements apply both when own aircraft has the lower aircraft
address and when the intruder aircraft has the lower aircraft address; and
(c)
where the intruder is equipped with an ACAS having a collision avoidance logic
identical to that of own ACAS:
(i)
the conditions relating to the performance of own aircraft, ACAS and pilot
apply equally to the intruder aircraft, ACAS and pilot;
(ii)
 RACs transmitted by one aircraft are received by the other; and
(iii)
the requirements apply both when own aircraft has the lower aircraft
address and when the intruder aircraft has the lower aircraft address.

(9)
COMPATIBILITY
BETWEEN
DIFFERENT
COLLISION
AVOIDANCE LOGIC DESIGNS
When considering alternative collision avoidance logic designs, certification authorities shall
verify that:
(a)
the performances of the alternative design are acceptable in encounters
involving ACAS units that use existing designs; and
(b)
the performances of the existing designs are not degraded by the use of the
alternative design.
Note.— To address the compatibility between different collision avoidance logic
designs, the conditions described in sub paragraph 1(8)(b) are the most severe that
can be anticipated in this respect.
2. Reduction in the risk of collision
Under the conditions of paragraph 1. the collision avoidance logic shall be such that the
expected number of collisions is reduced to the following proportions of the number expected
in the absence of ACAS:
a) when the intruder is not ACAS equipped 0.18;
b) when the intruder is equipped but does not respond 0.32; and
c) when the intruder is equipped and responds 0.04.
3.
Compatibility with air traffic management (ATM)
(1)
NUISANCE ALERT RATE
(a)
Under the conditions of Paragraph 1., the collision avoidance logic shall be such
that the proportion of RAs which are a “nuisance” shall not exceed:
.06 when own aircraft’s vertical rate at the time the RA is first issued is less
than 400 ft/min; or .08 when own aircraft’s vertical rate at the time the RA is
first issued exceeds 400 ft/min.
Note.— This requirement is not qualified by the ACAS equipage of the intruder
since it has negligible effect on the occurrence and frequency of nuisance RAs.
(b)
An RA shall be considered a “nuisance” for the purposes of Sub-paragraph
3.(1)(a) unless, at some point in the encounter in the absence of ACAS, the
horizontal separation and the vertical separation are simultaneously less than the
following values:

horizontal separation
vertical separation
above FL100
2.0NM
750 ft
above FL 100
1.2NM
750 ft
(2)
COMPATIBLE SENSE SELECTION
Under the conditions of Paragraph 1., the collision avoidance logic shall be such that the
proportion of encounters in which following the RA results in an altitude separation at closest
approach with the opposite sign to that occurring in the absence of ACAS shall not exceed the
following values:
(a)
when the intruder is not ACAS equipped 0.08;
(b)
when the intruder is equipped but does not respond 0.08; and
(c)
when the intruder is equipped and responds
0.12.

(3)
DEVIATIONS CAUSED BY ACAS
(a)
Under the conditions of Paragraph 1. the collision avoidance logic shall be such
that the number of RAs resulting in “deviations” greater than the values indicated
shall not exceed the following proportions of the total number of RAs:

For the purposes of sub-paragraph (3)(a), the “deviation” of the equipped aircraft from the original
trajectory shall be measured in the interval from the time at which the RA is first issued until the
time at which, following cancellation of the RA, the equipped aircraft has recovered its original
altitude rate. The deviation shall be calculated as the largest altitude difference at any time in this
interval between the trajectory followed by the equipped aircraft when responding to its RA and its
original trajectory.
4.
Relative value of conflicting objectives
The collision avoidance logic shall be such as to reduce the risk of collision (measured as
defined in paragraph 2.) and limit the disruption to ATM (measured as defined in paragraph 3.).
