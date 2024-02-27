SCHEDULE 5
regulations 45(1) and entire Part VIII

TECHNICAL SPECIFICATIONS RELATED TO SIGMET AND AIRMET
INFORMATION, AERODROME WARNINGS AND WIND SHEAR WARNINGS AND
ALERTS

PART I - SPECIFICATIONS RELATED TO SIGMET INFORMATION
1.
Format of SIGMET messages
(1) The content and order of elements in a SIGMET message shall be in
accordance with the template shown in Table A6-1A.
(2) Messages containing SIGMET information shall be identified as:
“SIGMET”.

(3) The sequence number referred to in the template in Table A6- 1A shall
correspond with the number of SIGMET messages issued for the flight
information region (FIR) since 0001 UTC on the day concerned. The
meteorological watch offices whose area of responsibility encompasses more than
one FIR and/or control area (CTA) shall issue separate SIGMET messages for each FIR
and/or CTA within their area of responsibility.

(4) In accordance with the template in Table A6-1A, only one of the following
phenomena shall be included in a SIGMET message, using the abbreviations as indicated
below—

(5) thunderstorm
(a)
Reporting thunderstorms at cruising levels irrespective of altitude—
(i)
obscured
OBSC TS
(ii)
embedded
EMBD TS
(iii) frequent
FRQ TS
(iv) squall line
SQL TS
(v)
obscured with hail
OBSC TSGR

(vi) embedded with hail
EMBD TSGR
(vii) frequent, with hail
FRQ TSGR
(viii) squall line with hail
SQL TSGR
(b)
Reporting tropical cyclone at cruising levels irrespective of altitude—
(i)
tropical cyclone with 10-minute mean
(ii)
TC (+ cyclone name) surface wind speed of 17 m/s (34 kt) or more

(c)
Reporting turbulence at cruising levels irrespective of altitude-
(i)
severe turbulence
SEV TURB

(d)
reporting icing at cruising levels irrespective of altitude—
(i)
severe icing
SEV ICE
(ii)
severe icing due to
SEV ICE
(iii) freezing rain
FZRA

(e)
reporting other phenomena at cruising levels irrespective of altitude—
(i)
severe mountain wave
SEV MTW
(ii)
heavy duststorm
HVY DS
(iii) heavy sandstorm
HVY SS
(iv) volcanic ash
VA (+ volcano name,
if known)
(v)
radioactive cloud
RDOACT CLD

(f)
SIGMET information shall not contain unnecessary descriptive material. In
describing the weather phenomena for which the SIGMET is issued, no
descriptive material additional to that given in paragrapg (5) shall be
included. SIGMET information concerning thunderstorms or a tropical
cyclone shall not include references to associated turbulence and icing.
(g)
Meteorological watch offices should issue SIGMET information in digital
form, in addition to the issuance of this SIGMET information in abbreviated
plain language.

Navigation)  Regulations, 2024

(h)
SIGMET if disseminated in digital form shall be formatted in accordance
with a globally interoperable information exchange model and shall use
extensible markup language (XML)/ geography markup language (GML).
(i)
SIGMET if disseminated in digital form shall be accompanied by the
appropriate metadata.

2.
Dissemination of SIGMET messages
(1) SIGMET messages shall be disseminated to meteorological watch offices,
WAFCs and to other meteorological offices in accordance with regional air
navigation agreement. SIGMET messages for volcanic ash shall also be
disseminated to volcanic ash advisory centres.

(2) SIGMET messages shall be disseminated to international OPMET databanks
and the centres designated by regional air navigation agreement for the
operation of aeronautical fixed service Internet-based services, in accordance
with regional air navigation agreement.

PART II—DETAILED CRITERIA RELATED TO SIGMET AND SPECIAL AIR-
REPORTS (UPLINK)

1.
Identification of the flight information region
(1) In cases where the airspace is divided into an FIR and an upper flight
information region (UIR), the SIGMET should be identified by the location indicator of
the air traffic services unit serving the FIR.

(2) The SIGMET message applies to the whole airspace within the lateral limits
of the FIR, i.e. to the FIR and to the UIR. The particular areas and/or flight levels affected
by the meteorological phenomena causing the issuance of the SIGMET are given in the
text of the message.

2.
Criteria related to phenomena included in SIGMET and AIRMET messages and
special air-reports (uplink)

(1) An area of thunderstorms and cumulonimbus clouds should be considered—
(a)
obscured (OBSC) if it is obscured by haze or smoke or cannot be readily
seen due to darkness;
(b)
embedded (EMBD) if it is embedded within cloud layers and cannot be

readily recognized;
(c)
isolated (ISOL) if it consists of individual features which affect, or are
forecast to affect, an area with a maximum spatial coverage less than 50 per
cent of the area concerned (at a fixed time or during the period of validity);
and
(d)
occasional (OCNL) if it consists of well-separated features which affect, or
are forecast to affect, an area with a maximum spatial coverage between 50
and 75 per cent of the area concerned (at a fixed time or during the period
of validity).
(2) An area of thunderstorms should be considered frequent (FRQ) if within that area there
is little or no separation between adjacent thunderstorms with a maximum spatial coverage
greater than 75 per cent of the area affected, or forecast to be affected, by the phenomenon
(at a fixed time or during the period of validity).

(3) Squall line (SQL) should indicate a thunderstorm along a line with little or no space
between individual clouds.

(4) Hail (GR) should be used as a further description of the thunderstorm, as necessary.

(5) Severe and moderate turbulence (TURB) should refer only to: low-level turbulence
associated with strong surface winds; rotor streaming; or turbulence whether in cloud or
not in cloud (CAT). Turbulence should not be used in connection with convective clouds.

(6) Turbulence shall be considered—

(a)
severe whenever the peak value of the cube root of EDR exceeds 0.7; and
(b)
moderate whenever the peak value of the cube root of EDR is above 0.4 and
below or equal to 0.7.
(7) Severe and moderate icing (ICE) should refer to icing in other than convective clouds.
Freezing rain (FZRA) should refer to severe icing conditions caused by freezing rain.

(8) A mountain wave (MTW) should be considered—
(a)
severe whenever an accompanying downdraft of 3.0 m/s (600 ft/min) or
more and/or severe turbulence is observed or forecast; and

Navigation)  Regulations, 2024

(b)
moderate whenever an accompanying downdraft of 1.75–3.0 m/s (350–600
ft/min) and/or moderate turbulence is observed or forecast.

(9) Sandstorm/duststorm should be considered—

(a)
heavy whenever the visibility is below 200 m and the sky is obscured; and
(b)
moderate whenever the visibility is:
(i)
below 200 m and the sky is not obscured; or
(ii)
between 200 m and 600 m.

PART III - SPECIFICATIONS RELATED TO AERODROME WARNINGS

1.
Format and dissemination of aerodrome warnings
(1) The aerodrome warnings shall be issued in accordance with the template in
Table A6-2 where required by operators or aerodrome services and shall be disseminated
in accordance with local arrangements to those concerned.

(2) The sequence number referred to in the template in Table A6-2 shall
correspond with the number of aerodrome warnings issued for the aerodrome since 0001
UTC on the day concerned.

(3) In accordance with the template in Table A6-2, aerodrome warnings should relate
to the occurrence or expected occurrence of one or more of the following phenomena:
(a)
tropical cyclone (to be included if the 10-minute mean surface wind
speed at the aerodrome is expected to be 17 m/s (34 kt) or more)
(b)
thunderstorm
(c)
hail
(d)
snow (including the expected or observed snow accumulation)
(e)
freezing precipitation
(f)
hoar frost or rime
(g)
sandstorm
(h)
duststorm

(i)
rising sand or dust
(j)
strong surface wind and gusts
(k)
squall
(l)
frost
(m)
volcanic ash
(n)
tsunami
(o)
volcanic ash deposition
(p)
toxic chemicals
(q)
other phenomena as agreed locally.

(4) Aerodrome warnings related to the occurrence or expected occurrence of
tsunami are not required where a national public safety plan for tsunami is integrated with
the “at risk” aerodrome concerned.

(5) The use of text additional to the abbreviations listed in the template in Table
A6-2 should be kept to a minimum. The additional text should be prepared in abbreviated
plain language using approved ICAO abbreviations and numerical values. If no ICAO
approved abbreviations are available for any weather phenomena, English plain language
text should be used.

2.
Quantitative criteria for aerodrome warnings

When quantitative criteria are necessary for the issue of aerodrome warnings covering, for
example, the expected maximum wind speed or the expected total snowfall, the criteria
used should be as agreed between the aerodrome meteorological office and the users
concerned.

PART IV - SPECIFICATIONS RELATED TO WIND SHEAR WARNINGS

1.
Detection of wind shear Recommendation.-

(1) Evidence of the existence of wind shear should be derived from-
(i)
ground-based, wind shear remote-sensing equipment, for example, Doppler
radar;
(ii)
ground-based, wind shear detection equipment, for example, a system of

Navigation)  Regulations, 2024

surface wind and/or pressure sensors located in an array monitoring a
specific runway or runways and associated approach and departure paths;
(iii)
aircraft observations during the climb-out or approach phases of flight to be
made in accordance with provisions of Part VI of these Regulations; or
(iv)
other meteorological information, for example, from appropriate sensors
located on existing masts or towers in the vicinity of the aerodrome or
nearby areas of high ground.

(2) Wind shear conditions are normally associated with the following
phenomena—
(i)
thunderstorms,
microbursts,
funnel
cloud
(tornado
or
waterspout), and gust fronts
(ii)
frontal surfaces
(iii)
strong surface winds coupled with local topography
(iv)
sea breeze fronts
(v)
mountain waves (including low-level rotors in the terminal area)
(vi)
low-level temperature inversions.

2.
Format and dissemination of wind shear warnings and alerts
(3) The wind shear warnings shall be issued in accordance with the template in
Table A6-3 and shall be disseminated in accordance with local arrangements to those
concerned.

(4) The sequence number referred to in the template in Table A6-3 shall
correspond with the number of wind shear warnings issued for the aerodrome since 0001
UTC on the day concerned.

(5) The use of text additional to the abbreviations listed in the template in Table A6-
3 should be kept to a minimum. The additional text should be prepared in abbreviated
plain language using approved ICAO abbreviations and numerical values. If no ICAO
approved abbreviations are available, English plain language text should be used.

(6) When an aircraft report is used to prepare a wind shear warning, or to confirm

a warning previously issued, the corresponding aircraft report, including the aircraft type,
should be disseminated unchanged in accordance with local arrangements to those
concerned.

(7) Following reported encounters by both arriving and departing aircraft, two
different wind shear warnings may exist: one for arriving aircraft and one for departing
aircraft.

(8) Specifications for reporting the intensity of wind shear recognizes that pilots,
when reporting wind shear, may use the qualifying terms “moderate”, “strong” or “severe”,
based to a large extent on their assessment of the intensity of the wind shear encountered.

(9) The wind shear alerts shall be disseminated from automated, ground- based, wind
shear remote-sensing or detection equipment in accordance with local arrangements to
those concerned.

(10)
Where microbursts are observed, reported by pilots or detected by ground-
based, wind shear detection or remote-sensing equipment, the wind shear warning and
wind shear alert should include a specific reference to microburst.

(11) Where information from ground-based, wind shear detection or remote-sensing
equipment is used to prepare a wind shear alert, the alert shall, if practicable, relate to
specific sections of the runway and distances along the approach path or take-off path as
agreed between the meteorological authority, the appropriate ATS authority and the
operators concerned.

(12) Information on wind shear is also to be included as supplementary information
in local routine reports, local special reports, METAR and SPECI in accordance with the
templates in Appendix 3, Tables A3-1 and A3-2.
Table A6-1A. Template for SIGMET and AIRMET messages
Key:  M
=
inclusion mandatory, part of every message;
C
=
inclusion conditional, included whenever applicable;
=
=
a double line indicates that the text following it should be placed
on the subsequent line.
Note 1.— The ranges and resolutions for the numerical elements included in SIGMET
messages are shown in Table A6-4 of this Schedule.

Note 2.— Severe or moderate icing and severe or moderate turbulence (SEV ICE, MOD
ICE, SEV TURB, MOD TURB) associated with thunderstorms, cumulonimbus

Navigation)  Regulations, 2024

clouds or tropical cyclones should not be included.

Element
Detailed content
SIGMET
template
AIRMET*
template
SIGMET
message
examples
AIRMET* message
examples
Location indicator of
FIR/CTA (M)1
ICAO location indicator
of the ATS unit serving
the FIR or CTA to which
the SIGMET/AIRMET
refers
nnnn
YUCC2 YUDD2
Identification (M)
Message identification
and sequence number3
SIGMET [n]
[n]n
AIRMET [n]
[n]n
SIGMET 1
SIGMET 01
SIGMET A01
AIRMET* 9
AIRMET * 19
AIRMET B19
Validity period (M)
Day-time groups
indicating the period of
validity in UTC
VALID nnnnnn/nnnnnn
VALID
010000/010400
VALID
221215/221600 VALID 101520/101800
VALID
251600/252200
VALID
152000/160000 VALID 192300/200300
Location indicator of
MWO (M)
Location indicator of
MWO originating the
message with a separating
hyphen
nnnn–
YUDO–2 YUSO–2
Name of the FIR/
CTA (M)
Location indicator and
name of the FIR/CTA4
for which the SIGMET/
AIRMET is issued
nnnn
nnnnnnnnnn or
UIR
or
FIR/UIRor
nnnn
nnnnnnnnnn
CTA
nnnn
nnnnnnnnnn
FIR[/n]
YUCC
AMSWELL
FIR2 YUDD
SHANLON2
UIR
FIR/UIR
YUDD
SHANLON
CTA2
YUCC AMSWELL
FIR/22 YUDD
SHANLON FIR2
IF THE SIGMET OR AIRMET MESSAGE IS TO BE CANCELLED, SEE DETAILS AT THE END OF THE
TEMPLATE.
Status indicator (C)5 Indicator of test or
exercise
TEST or
EXER
TEST or
EXER
TEST
EXER
TEST
EXE

phenomenon
(M)6
Description of
phenomenon
causing the
issuance of
SIGMET/
AIRMET
OBSC7 TS[GR8]
EMBD9 TS[GR8]
FRQ10 TS[GR8]
SQL11 TS[GR8]
TC nnnnnnnnnn
PSN Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn] CB
or TC NN12 PSN
Nnn[nn]
or Snn[nn]
Wnnn[nn]
or Ennn[nn] CB
SEV TURB13
SEV ICE14
SEV ICE (FZRA)14
SEV MTW15
HVY DS
HVY SS
[VA ERUPTION]
[MT nnnnnnnnnn]
[PSN Nnn[nn] or
Snn[nn]
Ennn[nn] or
Wnnn[nn]]
VA CLD
RDOACT CLD
SFC WIND nnn/
nn[n]MPS
(or
SFC WIND nnn/
nn[n]KT)
SFC VIS [n][n]nnM
(nn)16
ISOL17 TS[GR8]
OCNL18 TS[GR8]
MT OBSC
BKN CLD
nnn/[ABV][n]nnnM
(or BKN CLD
[n]nnn/[ABV][n]
nnnnFT)
or BKN CLD SFC/
[ABV][n]nnnM
(or BKN CLD
SFC/[ABV][n]
nnnnFT)
OVC CLD
nnn/[ABV][n]nnnM
(or OVC CLD
[n]nnn/[ABV][n]
nnnnFT)
or OVC CLD SFC/
[ABV][n]nnnM
(or OVC CLD
SFC/[ABV][n]
nnnnFT)
ISOL17 CB19
OCNL18 CB19
FRQ10 CB19
ISOL17 TCU19
OCNL18 TCU19
FRQ10 TCU19
MOD TURB13
MOD ICE14
MOD MTW15
OBSC TS
OBSC TSGR
EMBD TS
EMBD TSGR
FRQ TS
FRQ TSGR
SQL TS
SQL TSGR
TC GLORIA PSN N10
W060 CB
TC NN PSN S2030
E06030 CB
SEV TURB
SEV ICE
SEV ICE (FZRA)
SEV MTW
HVY DS
HVY SS
VA ERUPTION MT
ASHVAL2 PSN S15
E073 VA CLD
RDOACT CLD
SFC WIND
040/40MPS
SFC WIND
310/20KT
SFC VIS 1500M
(BR)
ISOL TS
ISOL TSGR
OCNL TS
OCNL TSGR
MT OBSC
BKN CLD
120/900M
BKN CLD
400/3000FT
BKN CLD
1000/5000FT
BKN CLD
SFC/3000M
BKN CLD SFC/
ABV10000FT
OVC CLD 270/
ABV3000M
OVC CLD 900/
ABV10000FT
OVC
CLD1000/5000FT
OVC CLD
SFC/3000M
OVC CLD SFC/
ABV10000FT
ISOL CB
OCNL CB
FRQ CB
ISOL TCU
OCNL TCU
FRQ TCU
MOD TURB
MOD ICE
MOD MTW
Observed or
forecast
phenomenon (M)
Indication
whether the
information is
observed and
expected to
continue, or
forecast
OBS [AT nnnnZ] or
FCST [AT nnnnZ]
OBS
OBS AT 1210Z
FCST
FCST AT 1815Z

Navigation)  Regulations, 2024

Location (C)20
Location
(referring to
latitude and
longitude (in
degrees and
minutes))
Nnn[nn] Wnnn[nn] or Nnn[nn] Ennn[nn] or
Snn[nn] Wnnn[nn] or Snn[nn] Ennn[nn]
or
N OF Nnn[nn] or S OF Nnn[nn] or N OF
Snn[nn] or
S OF Snn[nn] [AND]
W OF Wnnn[nn] or E OF Wnnn[nn] or W
OF Ennn[nn] or E OF Ennn[nn]
or
N OF Nnn[nn] or N OF Snn[nn] AND S OF
Nnn[nn] or
S OF Snn[nn]
or
W OF Wnnn[nn] or W OF Ennn[nn] AND
E OF Wnnn[nn] or E OF Ennn[nn]
or
N OF LINE21 or NE OF LINE21 or E OF
LINE21 or SE OF LINE21 or S OF LINE21
or SW OF LINE21 or W OF LINE21 or NW
OF LINE21 Nnn[nn] or Snn[nn] Wnnn[nn]
or Ennn[nn] – Nnn[nn] or Snn[nn]
Wnnn[nn] or Ennn[nn]
[– Nnn[nn] or Snn[nn] Wnnn[nn] or
Ennn[nn]] [– Nnn[nn] or Snn[nn] Wnnn[nn]
or Ennn[nn]]
[AND N OF LINE21 or NE OF LINE21
or E OF LINE21 or SE OF LINE21 or S
OF LINE21 or SW OF LINE21 or W OF
LINE21 or NW OF LINE21 Nnn[nn] or
Snn[nn] Wnnn[nn] or Ennn[nn] – Nnn[nn]
or Snn[nn] Wnnn[nn] or Ennn[nn]
[– Nnn[nn] or Snn[nn] Wnnn[nn] or
Ennn[nn]] [– Nnn[nn] or Snn[nn] Wnnn[nn]
or Ennn[nn]]]
or
WI21, 22 Nnn[nn] or Snn[nn] Wnnn[nn] or
Ennn[nn] –
Nnn[nn] or Snn[nn] Wnnn[nn] or Ennn[nn]
–
Nnn[nn] or Snn[nn] Wnnn[nn] or Ennn[nn]
–
[Nnn[nn] or Snn[nn] Wnnn[nn] or Ennn[nn]
–
Nnn[nn] or Snn[nn] Wnnn[nn] or Ennn[nn]]
or
APRX nnKM WID LINE21 BTN (or nnNM
WID LINE21 BTN) Nnn[nn] or Snn[nn]
Wnnn[nn] or Ennn[nn]
– Nnn[nn] or Snn[nn] Wnnn[nn] or
Ennn[nn]
[– Nnn[nn] or Snn[nn] Wnnn[nn] or
Ennn[nn]]
[– Nnn[nn] or Snn[nn] Wnnn[nn] or
Ennn[nn]]
or
ENTIRE UIR
or
ENTIRE FIR
or
ENTIRE FIR/UIR
or
ENTIRE CTA
N2020 W07005
N48 E010
S60 W160
S0530 E16530
N OF N50
S OF N5430
N OF S10
S OF S4530
W OF W155
E OF W45
W OF E15540
E OF E09015
N OF N1515 AND W OF E13530
S OF N45 AND N OF N40
N OF LINE S2520 W11510 – S2520
W12010
SW OF LINE N50 W005 – N60 W020
SW OF LINE N50 W020 – N45 E010
AND NE OF LINE N45 W020 – N40
E010
WI N6030 E02550 – N6055 E02500 –
N6050 E02630 – N6030 E02550
APRX 50KM WID LINE BTN N64
W017 – N60 W010 – N57 E010
ENTIRE FIR
ENTIRE UIR
ENTIRE FIR/UIR
ENTIRE CTA
WI 400KM OF TC CENTRE
WI 250NM OF TC CENTRE
WI 30KM OF N6030 E02550†

or23
WI nnnKM (or nnnNM) OF TC CENTRE
or24
WI nnKM (or nnNM) OF Nnn[nn] or
Snn[nn] Wnnn[nn] or Ennn[nn]

Navigation)  Regulations, 2024

Element
Detailed content SIGMET template AIRMET template
SIGMET message
examples
AIRMET message
examples
Level (C)20, 24 Flight level or
altitude
[SFC/]FLnnn or
[SFC/]nnnnM (or [SFC/][n]nnnnFT) or
FLnnn/nnn or
TOP FLnnn or
[TOP] ABV FLnnn (or [TOP] ABV [n]
nnnnFT)
[nnnn/]nnnnM (or [[n]nnnn/][n]nnnnFT)
or [nnnnM/]FLnnn (or [[n]nnnnFT/]
FLnnn)
or 23
TOP [ABV or BLW] FLnnn
FL180
SFC/FL070
SFC/3000M
SFC/10000FT
FL050/080
TOP FL390
ABV FL250
TOP ABV FL100
ABV 7000FT
TOP ABV 9000FT
TOP ABV 10000FT
3000M
2000/3000M
8000FT
6000/12000FT
2000M/FL150
10000FT/FL250
TOP FL500
TOP ABV FL500
TOP BLW FL450
Movement or
expected
movement (C)20,
25
Movement
or expected
movement
(direction and
speed) with
reference to
one of the
sixteen points
of compass, or
stationary
MOV N [nnKMH] or MOV NNE
[nnKMH] or
MOV NE [nnKMH] or MOV ENE
[nnKMH] or
MOV E [nnKMH] or MOV ESE
[nnKMH] or
MOV SE [nnKMH] or MOV SSE
[nnKMH] or
MOV S [nnKMH] or MOV SSW
[nnKMH] or
MOV SE
MOV NNW
MOV E 40KMH
MOV E 20KT
MOV WSW 20KT
STNR
MOV SW [nnKMH] or MOV WSW
[nnKMH] or
MOV W [nnKMH] or MOV WNW
[nnKMH] or
MOV NW [nnKMH] or MOV NNW
[nnKMH]
(or MOV N [nnKT] or MOV NNE
[nnKT] or
MOV NE [nnKT] or MOV ENE [nnKT]
or
MOV E [nnKT] or MOV ESE [nnKT] or
MOV SE [nnKT] or MOV SSE [nnKT]
or
MOV S [nnKT] or MOV SSW [nnKT] or
MOV SW [nnKT] or MOV WSW
[nnKT] or
MOV W [nnKT] or MOV WNW [nnKT]
or

MOV NW [nnKT] or MOV NNW
[nnKT])
or
STNR
Changes in
intensity (C)20
Expected
changes in
intensity
INTSF or
WKN or
NC
INTSF
WKN
NC
Forecast time
(C)25
Indication of the
forecast time of
phenomenon
FCST AT nnnnZ
—
FCST AT 2200Z
—
TC forecast
position (C)23
Forecast
position of
TC centre at
the end of the
validity period
of the SIGMET
message
TC CENTRE PSN
Nnn[nn] or Snn[nn]
Wnnn[nn]
or Ennn[nn]
—
TC CENTRE PSN N1030
TC CENTRE PSN
E1600015
—

Navigation)  Regulations, 2024

Forecast position
(C)20, 25, 26
Forecast
position of
phenomenon at
the end of the
validity period
of the SIGMET
message
Nnn[nn] Wnnn[nn]
or
Nnn[nn] Ennn[nn] or
Snn[nn] Wnnn[nn] or
Snn[nn] Ennn[nn]
or
N OF Nnn[nn] or
S OF Nnn[nn] or
N OF Snn[nn] or
S OF Snn[nn] [AND]
W OF Wnnn[nn] or
E OF Wnnn[nn] or
W OF Ennn[nn] or
E OF Ennn[nn]
or
N OF Nnn[nn] or
N OF Snn[nn] AND
S OF Nnn[nn] or S
OF Snn[nn]
or
W OF Wnnn[nn] or
W OF Ennn[nn]
AND E OF
Wnnn[nn] or E OF
Ennn[nn]
or
N OF LINE21 or
NE OF LINE21 or
E OF LINE21 or
SE OF LINE21
or
S OF LINE21 or
SW OF LINE21 or
W OF LINE21 or
NW OF LINE21
Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn] –
Nnn[nn] or Snn[nn]
Wnnn[nn] or
Ennn[nn]
[– Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn]]
[AND N OF LINE21
or
NE OF LINE21 or
E OF LINE21 or
SE OF LINE21 or
S OF LINE21 or
SW OF LINE21 or
W OF LINE21 or
NW OF LINE21
Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn] –
—
N30 W170
N OF N30
S OF S50 AND W OF
E170
S OF N46 AND N OF N39
NE OF LINE N35 W020 –
N45 W040
SW OF LINE N48 W020
– N43 E010 AND NE OF
LINE N43 W020 – N38
E010
WI N20 W090 – N05
W090 – N10 W100 – N20
W100 – N20 W090
APRX 50KM WID LINE
BTN N64 W017 – N57
W005 – N55 E010 – N55
E030
ENTIRE FIR
ENTIRE UIR
ENTIRE FIR/UIR
ENTIRE CTA
NO VA EXP
WI 30KM OF N6030
E02550†
—

Nnn[nn] or Snn[nn]
Wnnn[nn] or
Ennn[nn]
[– Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn]]]

Navigation)  Regulations, 2024

or
WI21, 22 Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn]
– Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn]
– Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn] –
Nnn[nn] or Snn[nn]
Wnnn[nn] or
Ennn[nn]
or
APRX nnKM
WID LINE21
BTN (nnNM WID
LINE21 BTN)
Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn] –
Nnn[nn] or Snn[nn]
Wnnn[nn] or
Ennn[nn]
[– Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn]]
[ – Nnn[nn] or
Snn[nn] Wnnn[nn]
or Ennn[nn]]
or
ENTIRE FIR
or
ENTIRE UIR
or
ENTIRE FIR/UIR
or
ENTIRE CTA
or27
NO VA EXP
or24
WI nnKM (or
nnNM) OF
Nnn[nn] or Snn[nn]
Wnnn[nn] or
Ennn[nn]
Repetition of
elements (C)28
Repetition
of elements
included in
a SIGMET
message for
volcanic ash
cloud or tropical
cyclone
[AND]28
—
AND
—
OR

Navigation)  Regulations, 2024

Cancellation of
SIGMET/
AIRMET (C)29
Cancellation
of SIGMET/
AIRMET
referring to its
identification
CNL SIGMET [n][n]
n nnnnnn/nnnnnn
Or 27
CNL SIGMET
[n][n]n nnnnnn/
nnnnnn
VA MOV TO nnnn
FIR
CNL AIRMET [n]
[n]n
nnnnnn/nnnnnn
CNL SIGMET 2
101200/101600
CNL SIGMET A13
251030/251430 VA MOV
TO YUDO FIR2
CNL
AIRMET 05
151520/151800

Notes.—
1.
Fictitious location.
2.
Used only when the message issued to indicate that a test or an exercise is taking place. When the word “TEST” or the
abbreviation “EXER” is included, the message may contain information that should not be used operationally or will
otherwise end immediately after the word “TEST”. [Applicable 7 November 2020]
3.
The use of cumulonimbus (CB) and towering cumulus (TCU) is restricted to AIRMETs.
4.
In the case of volcanic ash cloud or cumulonimbus clouds associated with a tropical cyclone covering more than one area
within the FIR, these elements can be repeated, as necessary.
5.
A straight line is to be used between two points drawn on a map in the Mercator projection or between two points which
crosses lines of longitude at a constant angle.
6.
The number of coordinates should be kept to a minimum and should not normally exceed seven.
7.
Only for SIGMET messages for tropical cyclones.
8.
Only for SIGMET messages for radioactive cloud. When detailed information on the release is not available, a radius of
up to 30 kilometres (or 16 nautical miles) from the source may be applied; and a vertical extent from surface (SFC) to
the upper limit of the flight information region/upper flight information region (FIR/UIR) or control area (CTA) is to be
applied. [Applicable 7 November 2020]
9.
The elements “forecast time” and “forecast position” are not to be used in conjunction with the element “movement or
expected movement”.
10.
The levels of the phenomena remain fixed throughout the forecast period.
11.
Only for SIGMET messages for volcanic ash.
12.
To be used for two volcanic ash clouds or two centres of tropical cyclones simultaneously affecting the FIR concerned..
13.
End of the essage (as the SIGMET/AIRMET message is being cancelled

AIRMET*- Not applicable in accordance with AFI Regional Air Navigation Agreement

Table A6-1B. Template for special air-reports (uplink)

Key:
M =
inclusion mandatory, part of every message;
C
=
inclusion conditional, included whenever applicable;
=
=
a double line indicates that the text following it should be placed
on the subsequent line.
Note. — The ranges and resolutions for the numerical elements included in special air-
reports are shown in Table A6-4 of this appendix.

Element
Detailed content
Template1,2
Examples
Identification (M)
Message identification
ARS
ARS
Aircraft identification (M)
Aircraft radiotelephony
call sign
nnnnnn
VA8123
Observed phenomenon (M)
Description of observed
phenomenon causing the
issuance of the special
air- report4
TS TSGR
SEV TURB SEV ICE
SEV MTW HVY SS
VA CLD
VA [MT nnnnnnnnnn]
MOD TURB MOD ICE
TS TSGR
SEV TURB SEV ICE
SEV MTW HVY SS
VA CLD VA
VA MT ASHVAL5
MOD TURB MOD ICE
Observation time (M)
Time of observation of
observed phenomenon
OBS AT nnnnZ
OBS AT 1210Z
Location (C)
Location (referring to
NnnnnWnnnnn
or N2020W07005
latitude and longitude (in NnnnnEnnnnn
or S4812E01036
degrees and minutes)) of SnnnnWnnnnn
or
observed phenomenon
SnnnnEnnnnn
Level (C)
Flight level or altitude of
observed phenomenon
FLnnn or
FLnnn/nnn or
nnnnM (or [n]nnnnFT)
FL390 FL180/210 3000M
12000FT

Notes.
1.
No wind and temperature to be uplinked to other aircraft in flight.
2.
Fictitious call sign.
3.
In the case of special air-report for volcanic ash cloud, the vertical extent (if observed)
and name of the volcano (if known) can be used.
4.
Fictitious location.

Navigation)  Regulations, 2024

Table A6-2.  Template for aerodrome warnings

Key:
M  =
inclusion mandatory, part of every message;
C
=
inclusion conditional, included whenever applicable.
Note 1. — The ranges and resolutions for the numerical elements included in aerodrome
warnings are shown in Table A6-4 of this schedule.
Note 2. —  The explanations for the abbreviations can be found in the Procedures for Air
Navigation Services — ICAO Abbreviations and Codes (PANS-ABC, Doc
8400).
Element
Detailed content
Templates
Examples
Location indicator of
the aerodrome (M)
Location indicator of the
aerodrome
nnnn
YUCC1
Identification of the
type of message (M)
Type of message and
sequence number
AD WRNG [n]n
AD WRNG 2
Validity period (M)
Day and time of validity
period in UTC
VALID nnnnnn/nnnnnn
VALID 211230/211530
IF THE AERODROME WARNING IS TO BE CANCELLED, SEE DETAILS AT THE END OF THE TEMPLATE.
Phenomenon (M)2
Description of
phenomenon causing the
issuance of the aerodrome
warning
TC3 nnnnnnnnnn or
[HVY] TS or
GR or
[HVY] SN [nnCM]3 or [HVY] FZRA
or [HVY] FZDZ or RIME4 or
[HVY] SS or
[HVY] DS or
SA or
DU or
SFC WSPD nn[n]MPS
MAX nn[n]
(SFC WSPD nn[n]KT
MAX nn[n]) or
SFC WIND nnn/nn[n]MPS MAX nn[n]
(SFC WIND nnn/nn[n]KT MAX nn[n])
or
SQ or FROST or TSUNAMI or
VA[DEPO] or TOX CHEM or
Free text up to 32 characters5
TC ANDREW HVY SN
25CM
SFC WSPD 20MPS MAX
30 VA
TSUNAMI
Observed or forecast
phenomenon (M)
Indication whether the
information is observed
and expected to continue,
or forecast
OBS [AT nnnnZ] or
FCST
OBS AT 1200Z OBS
Changes in intensity
(C)
Expected changes in
intensity
INTSF or
WKN or
NC
WKN
OR

Cancellation of
aerodrome warning6
Cancellation of aerodrome warning
referring to its identification
CNL AD WRNG [n]n nnnnnn/
nnnnnn
CNL AD WRNG 2
211230/2115306
Notes.—
1.
Fictitious location.
2.
One phenomenon or a combination thereof phenomena.
3.
Hoar frost or rime.
4.
End of the message (as the aerodrome warning is being cancelled).
Table A6-3.  Template for wind shear warnings
Key: M =  inclusion mandatory, part of every message;
C  = inclusion conditional, included whenever applicable.
Note 1. —
The ranges and resolutions for the numerical elements included in wind
shear warnings are shown in Table A6-4 of this Schedule.
Note 2. —
The explanations for the abbreviations can be found in the PANS-ABC (Doc 8400).

Element
Detailed content
Template(s)
Example
Location indicator of the
aerodrome (M)
Location indicator of the
aerodrome
nnnn
YUCC1
Identification of the type
of message (M)
Type of message and sequence
number
WS WRNG [n]n
WS WRNG 1
Time of origin and
validity period (M)
Day and time of issue and,
where applicable, validity
period in UTC
nnnnnn [VALID TL nnnnnn] or
[VALID nnnnnn/nnnnnn]
211230 VALID TL 211330
221200 VALID
221215/221315
IF THE WIND SHEAR WARNING IS TO BE CANCELLED, SEE DETAILS AT THE END OF THE TEMPLATE.
Phenomenon (M)
Identification of the
phenomenon and its location
[MOD] or [SEV] WS IN APCH
or
[MOD] or [SEV] WS [APCH]
RWYnnn
or
[MOD] or [SEV] WS IN
CLIMB-OUT
or
[MOD] or [SEV] WS CLIMB-
OUT RWYnnn or
MBST IN APCH or
MBST [APCH] RWYnnn
or
MBST IN CLIMB-OUT or
MBST CLIMB-OUT RWYnnn
WS APCH RWY12 MOD
WS RWY34
WS IN CLIMB-OUT
MBST APCH RWY26
MBST IN CLIMB-OUT
Observed, reported or
forecast phenomenon (M)
Identification whether the
phenomenon is observed
or reported and expected to
continue, or forecast
REP AT nnnn nnnnnnnn or
OBS [AT nnnn] or
FCST
REP AT 1510 B747 OBS
AT 1205 FCST

Navigation)  Regulations, 2024

Details of the
phenomenon (C)2
Description of phenomenon
causing the issuance of the
wind shear warning
SFC WIND: nnn/nnMPS (or
nnn/nnKT) nnnM (nnnFT)-
WIND: nnn/nnMPS (or nnn/
nnKT)
or
nnKMH (or nnKT) LOSS nnKM
(or nnNM)
FNA RWYnn
or
nnKMH (or nnKT) GAIN nnKM
(or nnNM) FNA RWYnn
SFC WIND: 320/5MPS
60M-WIND: 360/13MPS
(SFC WIND: 320/10KT
200FT-WIND: 360/26KT)
60KMH LOSS 4KM FNA
RWY13 (30KT LOSS 2NM
FNA RWY13)
OR
Cancellation of wind
shear warning3
Cancellation of wind shear
warning referring to its
identification
CNL WS WRNG [n]n nnnnnn/
nnnnnn
CNL WS WRNG 1
211230/2113303
Notes.—
1.
Fictitious location.
2.
Additional provisions.
3.
End of the message (as the wind shear warning is being cancelled).
Table A6-4. Ranges and resolutions for the numerical elements included in volcanic
ash and tropical cyclone advisory messages, SIGMET/AIRMET messages and
aerodrome and wind shear warnings.
Element as specified in Appendices 2 and 6
Range
Resolution
Summit elevation:
M
000 – 8 100
1
FT
000 – 27 000
1
Advisory number:
for VA (index)*
000 – 2 000
1
for TC (index)*
00 – 99
1
Maximum surface wind:
MPS
00 – 99
1
KT
00 – 199
1
Central pressure:
hPa
850 – 1 050
1
Surface wind speed:
MPS
15 – 49
1
KT
30 – 99
1
Surface visibility:
M
0000 – 0750
50
M
0800 – 5 000
100
Cloud: height of base:
M
000 – 300
30
FT
000 – 1 000
100
Cloud: height of top:
M
000 – 2 970
30
M
3 000 – 20 000
300
FT
000 – 9 900

FT
10 000 – 60 000
1 000
Latitudes:
° (degrees)
00 – 90
1
΄ (minutes)
00 – 60
1
Longitudes:
° (degrees)
000 – 180
1
΄ (minutes)
00 – 60
1
Flight levels:
000 – 650
10
Movement:
KMH
0 – 300
10
KT
0 – 150
5
* Non-dimensional

Navigation)  Regulations, 2024

Example A6-1. SIGMET and AIRMET message and the corresponding
cancellations

SIGMET
Cancellation of SIGMET
YUDD SIGMET 2 VALID 101200/101600
YUSO – YUDD SHANLON FIR/UIR OBSC
TS FCST

S OF N54 AND E OF W012 TOP FL390 MOV
E 20KT WKN
YUDD SIGMET 3 VALID 101345/101600
YUSO – YUDD SHANLON FIR/UIR CNL
SIGMET 2 101200/101600

Cancellation of SIGMET
Cancellation of SIGMET
YUDD SIGMET 3 VALID 101345/101600
YUSO – YUDD SHANLON FIR/UIR CNL
SIGMET 2 101200/101600

YUDD AIRMET 2 VALID
151650/151800 YUSO – YUDD
SHANLON FIR CNL AIRMET 1
151520/151800

Example A6-2. SIGMET message for tropical cyclone

YUCC SIGMET 3 VALID 251600/252200 YUDO –
YUCC AMSWELL FIR TC GLORIA PSN N2706 W07306 CB OBS AT 1600Z WI
250NM OF TC CENTRE TOP FL500 NC FCST AT 2200Z TC CENTRE PSN N2740
W07345

Meaning:

The third SIGMET message issued for the AMSWELL* flight information region
(identified by YUCC Amswell area control centre) by the Donlon/International*
meteorological watch office (YUDO) since 0001 UTC; the message is valid from 1600
UTC to 2200 UTC on the 25th of the month; tropical cyclone Gloria at 27 degrees  6
minutes north and 73 degrees 6 minutes west; cumulonimbus was observed at 1600
UTC within 250 nautical miles of the centre of the tropical cyclone with top at flight
level 500; no changes in intensity are expected; at 2200 UTC the centre of the tropical
cyclone is forecast to be located at 27 degrees 40 minutes north and 73 degrees 45
minutes west.

* Fictitious location

Navigation)  Regulations, 2024

Example A6-3. SIGMET message for volcanic ash

YUDD SIGMET 2 VALID 211100/211700 YUSO –
YUDD SHANLON FIR/UIR VA ERUPTION MT ASHVAL PSN S1500 E07348 VA CLD OBS
AT 1100Z APRX 50KM WID LINE BTN S1500 E07348 – S1530 E07642 FL310/450 INTSF FCST
AT 1700Z APRX 50KM WID LINE BTN S1506 E07500 – S1518 E08112 – S1712 E08330

Meaning:

The second SIGMET message issued for the SHANLON* flight information region (identified by
YUDD Shanlon area control centre/upper flight information region) by the Shanlon/ International*
meteorological watch office (YUSO) since 0001 UTC; the message is valid from 1100 UTC to 1700
UTC on the 21st of the month; volcanic ash eruption of Mount Ashval* located at 15 degrees south
and 73 degrees 48 minutes east; volcanic ash cloud observed at 1100 UTC in an approximatly 50
km wide line between 15 degrees south and 73 degrees 48 minutes east, and 15 degrees 30 minutes
south and 76 degrees 42 minutes east; between flight levels 310 and 450, intensifying at 1700 UTC
the volcanic ash cloud is forecast to be located in an approximate 50 km wide line between 15 degrees
6 minutes south and 75 degrees east, 15 degrees 18 minutes south and 81 degrees 12 minutes
east, and 17 degrees 12 minutes south and 83 degrees 30 minutes east.

* Fictitious location

Example A6-4. SIGMET message for radioactive cloud

YUCC SIGMET 2 VALID 201200/201600 YUDO –
YUCC AMSWELL FIR RDOACT CLD OBS AT 1155Z WI S5000 W14000 – S5000 W13800 –
S5200 W13800 – S5200 W14000 – S5000 W14000 SFC/FL100 WKN FCST AT 1600Z WI S5200
W14000 – S5200 W13800 – S5300 W13800 – S5300 W14000 – S5200 W14000
Meaning:
The second SIGMET message issued for the AMSWELL* flight information region (identified by
YUCC Amswell area control centre) by the Donlon/International* meteorological watch office
(YUDO) since 0001 UTC; the message is valid from 1200 UTC to 1600 UTC on the 20th of the
month; radioactive cloud was observed at 1155 UTC within an area bounded by 50 degrees 0
minutes south 140 degrees 0 minutes west to 50 degrees 0 minutes south 138
degrees 0 minutes west to 52 degrees 0 minutes south 138 degrees 0 minutes west to
52 degrees 0 minutes south 140 degrees 0 minutes west to 50 degrees 0 minutes south 140 degrees
0 minutes west and between the surface and flight level 100; the radioactive cloud is expected to
weaken in intensity; at 1600 UTC the radioactive cloud is forecast to be located within an area
bounded by 52 degrees 0 minutes south 140 degrees 0 minutes west to 52 degrees 0 minutes south
138 degrees 0 minutes west to 53 degrees 0 minutes south
138 degrees 0 minutes west to 53 degrees 0 minutes south 140 degrees 0 minutes west to 52

degrees 0 minutes south 140 degrees 0 minutes west.
* Fictitious location

Navigation)  Regulations, 2024

Example A6-5. SIGMET message for severe turbulence

YUCC SIGMET 5 VALID 221215/221600 YUDO –
YUCC AMSWELL FIR SEV TURB OBS AT 1210Z N2020 W07005 FL250 INTSF FCST AT
1600Z S OF N2020 AND E OF W06950

Meaning:
The fifth SIGMET message issued for the AMSWELL* flight information region (identified by
YUCC Amswell area control centre) by the Donlon/International* meteorological watch office
(YUDO) since 0001 UTC; the message is valid from 1215 UTC to 1600 UTC on the 22nd of the
month; severe turbulence was observed at 1210 UTC 20 degrees 20 minutes north and 70 degrees 5
minutes west at flight level 250; the turbulence is expected to strengthen in intensity; at 1600 UTC
the severe turbulence is forecast to be located south of 20 degrees 20 minutes north and east of 69
degrees 50 minutes west.

* Fictitious location

Example A6-6. AIRMET message for moderate mountain wave
YUCC AIRMET 2 VALID 221215/221600 YUDO –
YUCC AMSWELL FIR MOD MTW OBS AT 1205Z N48 E010 FL080 STNR NC

Meaning:

The second AIRMET message issued for the AMSWELL* flight information region (identified by
YUCC Amswell area control centre) by the Donlon/International* meteorological watch office
(YUDO) since 0001 UTC; the message is valid from 1215 UTC to 1600 UTC on the 22nd of the
month; moderate mountain wave was observed at 1205 UTC at 48 degrees north and 10 degrees east
at flight level 080; the mountain wave is expected to remain stationary and not to undergo any changes
inintensity.

* Fictitious location
