6. Insertion of Fifth Schedule into the principal Act

The principal Act is amended by inserting immediately after the Fourth Schedule a Fifth Schedule
to contain the following information—

“FIFTH SCHEDULE
   (Section 16A)
ADVANCE CARGO INFORMATION
ELECTRONIC MANIFEST MANAGEMENT ASYCUDA

PART 1

CARGO MANIFEST DATA FIELDS

No.
DATA FIELDS
DESCRIPTION
MANDATORY
Tracking No’s
from
Consultant
Report
General Information
General details with
respect to voyage and
conveyance
YES
Office of
departure/arrival
Code of the Customs
office of departure or
arrival
YES
Voyage number/ Flight
number
Voyage number, which
uniquely identifies the
current journey of the
means of transport
(conveyance)
YES
3
Date of departure
Date when the means
of transport leaves the
place of departure

No.19 of 2018                                                               9         Customs (Control and Management)

DATA FIELDS
DESCRIPTION
MANDATORY
4
Date of arrival
Estimated date when
the means of transport
arrives at the place of
destination
YES
5
Time of arrival
Estimated time when
the means of transport
arrives at the place of
destination
NO
6
Place of departure
Place (LOCODE)
where current voyage
begins on the current
means of transport
YES
7
Place of destination
Place (LOCODE)
where current voyage
ends for the current
means of transport
YES

SHIPPING INFORMATION
YES
9
Carrier code
Carrier code assigned
to the party
undertaking the
transport of the goods
YES
10
Shipping Agent
Code of the Shipping
Agent in charge of the
ship
reporting during the
stay in port
YES

TOTALS

YES
11
Bills
Total number of
waybills on manifest

Customs (Control and Management)               10                                                       No.19 of 2018.

DATA FIELDS
DESCRIPTION
MANDATORY
12
Packages
Total number of
packages on manifest
YES
13
Vehicles
Total number of
motor vehicles on
manifest
YES
14
Containers
Total number of
containers on
manifest
YES
15
Gross Weight
Total gross weight
contained in the
manifest
YES

TRANSPORT

YES
16
Mode
Identifying the mode
of transport
YES
17
Nationality
Flag/Nationality of
means of transport
YES
18
Identity
Ship’s name
YES
19
Registration
Vessel or aircraft
registration number
YES
20
Place
Port where the vessel
was registered
NO
21
Date
Date of registration
NO
22
Master
Name of Captain of
vessel or aircraft
YES

TONNAGE

No.19 of 2018                                                               11         Customs (Control and Management)

DATA FIELDS
DESCRIPTION
MANDATORY
23
Gross and Net Tonnage
Tonnage of the ship -
Information data not
requested for Customs
management of the
manifest purpose
YES
24
Office of destination
Office of destination.
Code of the Customs
office of destination
in case of transit
Conditional

CO-LOADER

25
Co-loader code
Carrier code of the
party sharing the
vessel or aircraft
when multiple parties
involved
Conditional
BL
WAYBILL SEGMENT
YES
26
Waybill reference
number
This is the «
Identifier» of the
transport document.
This is the reference
assigned by the
carrier or agent (e.g.
Bill of lading or
Airway bill number; it
is unique  in the
manifest)
YES
27
Waybill type
Alphanumeric code
for the type of
transport document

Customs (Control and Management)               12                                                       No.19 of 2018.

DATA FIELDS
DESCRIPTION
MANDATORY
28
Nature
Code of the
document: export-22,
import-23, transit-24,
transhipment-28,
FROB-26.
YES
29
Waybill Line
The ‘line number’ is a
sequence number
used to identify each
item –bill of lading or
airway bill in the
manifest
YES
30
Previous Document
Reference of the
previous document
(master waybill) when
consolidated cargo
Conditional
31
UCR
Unique consignment
reference number
NO
32
Place of loading
Place (LOCODE)
where the goods were
originally loaded on
the means of transport
YES
33
Place of unloading
Place (LOCODE)
where the goods will
be ultimately
unloaded/discharged
from the means of
transport
YES
34
FAS/Liner
Terms of conditions
for transported goods
(accepted values F or
L)

No.19 of 2018                                                               13         Customs (Control and Management)

DATA FIELDS
DESCRIPTION
MANDATORY

CARRIER

YES
35
Carrier
Carrier Code, name
and address of the
party undertaking the
transport of the goods.
YES
36
Shipping agent
Code of the Shipping
Agent in charge of the
ship management
during the stay in port
YES

EXPORTER/ SHIPPER
YES
37
Exporter code
Exporter Code
NO
38
Exporter name
Exporter Name
YES
39
Exporter address
Exporter Address

YES

TRANSPORT

YES
40
Place of loading on
current transport
Place (LOCODE) where
the goods were loaded
on current transport (if
there was a change of
vessel, it would be
recorded here)

Customs (Control and Management)               14                                                       No.19 of 2018.

DATA FIELDS
DESCRIPTION
MANDATORY
41
Place of discharge
from current
transport
Place (LOCODE) where
the goods will be
discharged from current
transport(if there was
further transhipment to
be done, it would be
recorded here)
YES

NOTIFY

YES
42
Notify code
Code of the notifying
party.
NO
43
Notify name
Name of the notifying
party
YES
44
Notify address
Address of the notifying
party
YES

CONSIGNEE

YES
45
Consignee
Consignee code
NO
46
Consignee name
Name of the consignee
YES
47
Consignee address
Full address of the
consignee
YES

GOODS DETAILS

YES
48
Total containers
Total number of
containers for this
transport document.
YES
49
Packages codes
Kind of packages
(packaging type code)
YES
50
Marks
Marks and Numbers

No.19 of 2018                                                               15         Customs (Control and Management)

DATA FIELDS
DESCRIPTION
MANDATORY
51
Manifested packages
Number of packages as
indicated on the waybill.
YES
52
Vehicles
Total number of
vehicles for this waybill
YES
53
Manifested gross
weight
Gross weight as
indicated on the waybill.
This field must be
accurately captured as
the data are compared to
the «Totals»
information of the
general segment.
YES
54
Volume (CBM)
Volume of the goods in
cubic metres.
NO
55
Description of goods
Commercial description
of the goods from the
waybill data (e.g.
clothes, machines…).
YES
56
H.S. Code
Tariff Code for goods
NO
57
UNDG
Dangerous goods code
(UNDG)
Conditional
58
Place of Origin
Place where goods are
loaded into container for
shipment (free text area)
NO
59
Place of Destination
Place where goods will
unloaded from container
(free text area)
NO

Customs (Control and Management)               16                                                       No.19 of 2018.

DATA FIELDS
DESCRIPTION
MANDATORY
60
Location
Code of the place where
the goods are located in
a shed or container park.
NO

DECLARED VALUES AND SEAL DETAILS
YES
61
Value code
Value code
YES
62
P/C
Prepaid or collect
indicator for the value
code
Conditional
63
Amount
Amount for the value
code
YES
64
Currency
Currency code for the
value code
YES
65
Seals Number
Number of seals
affixed on non
containerized cargo
Conditional
66
Marks of seals
Description Marks or
references number of
seals.
Conditional
67
Party
Code of the party
having affixed the
seals.
Conditional
68
Information
Additional
Information when
required.
NO
CT
CONTAINER SEGMENT
NO
69
Container Number
Container number(s)
for container(s)
relating to waybill.

No.19 of 2018                                                               17         Customs (Control and Management)

DATA FIELDS
DESCRIPTION
MANDATORY
70
Number of packages
Number of packages
in container
YES
71
Ctn. Type
Container size-type
YES
72
E/F
Empty/Full indicator
YES
73
Seal Number
Quantity of seals
affixed and seal
numbers (3 fields)
YES
74
Party
Party affixing the
seals
YES
75
Empty Weight
Empty weight of
container (KG)
YES
76
Goods Weight
Weight of goods in
container (KG)
YES
77
Min. Temp.CE
Minimum
temperature in Celsius
for refrigerated
containers
Conditional
78
Max.Temp.CE
Maximum
temperature in Celsius
for refrigerated
containers
Conditional
79
Humidity
Temperature in
Celsius that the goods
should be stored.
Conditional
80
Dangerous Code
UNDG code for
dangerous goods.
Conditional

Customs (Control and Management)               18                                                       No.19 of 2018.

DATA FIELDS
DESCRIPTION
MANDATORY
81
H.S. Code
Tariff Code for goods
in container.
NO
82
Goods Description
 Description of goods
in container.
YES
83
Ctn Disposition
(Cargo disposition,
accepted values "CY.
CFS and P.
UNSTUFF). Required
only when BL nature
23 and container is
not empty
Conditional
84
Volume
Volume of cargo per
container
Yes
85
Container line code
Code identifying
shipping container
owner.
Yes
VS
Vehicle Segment
NO
86
Chasis Number
Chasis Number of
Vehicle
YES
87
Engine Number
Engine Number of
Vehicle
YES
88
Engine Size
Engine (cc) or (kw)
YES
89
Odometer Reading
Mileage of vehicle
YES
90
Make/Brand
Make and Brand of
Vehicle
YES
91
Year
Year of Manufacture

No.19 of 2018                                                               19         Customs (Control and Management)

DATA FIELDS
DESCRIPTION
MANDATORY
92
Colour
Colour of Vehicle
YES
93
New/Used
If vehicle new or used
YES

PART 2

ADVANCE PASSENGER INFORMATION

(A) Data relating to the flight or voyage (Header Data):

1. Flight Identification

2. Vessel Identification Number

3. Vessel Name

4. Country of Registration
5. Agent/Owner

6. Call Sign (if applicable)
