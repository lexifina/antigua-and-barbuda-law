SCHEDULE 16
MODE S EXTENDED SQUITTER RECEIVING SYSTEM CHARACTERISTICS
(ADS-B IN AND TIS-B IN)
Note 1.— The paragraphs herein describe the required capabilities for 1 090 MHz
receivers used for the reception of Mode S extended squitter transmissions that convey
ADS-B and/or TIS-B messages. Airborne receiving systems support ADS-B and TIS-B
reception while ground receiving systems support only ADS-B reception.
Note 2.— Detailed technical provisions for Mode S extended squitter receivers can be
found within RTCA DO-260B/ EUROCAE ED-102A, “Minimum Operational
Performance Standards for 1 090 MHz Extended Squitter Automatic Dependent
Surveillance – Broadcast (ADS-B) and Traffic Information Services – Broadcast (TIS-
B).”
(1)
Mode S extended squitter receiving system functional requirements
(a)
Mode S extended squitter receiving systems shall perform the message exchange
function (receive) and the report assembler function.
Note.— The extended squitter receiving system receives ADS-B Mode S extended
squitter messages and outputs ADS-B reports to client applications. Airborne
receiving systems also receive TIS-B extended squitter messages and output TIS-B
reports to client applications. This functional model (shown in Figure 14-1) depicts
both airborne and ground 1 090 MHz ADS-B receiving systems.
(b)
Mode S extended squitter receiver classes. The required functionality and
performance characteristics for the Mode S extended squitter receiving system
will vary depending on the ADS-B and TIS-B client applications to be supported
and the operational use of the system. Airborne Mode S extended squitter
receivers shall be consistent with the definition of receiving system classes shown
in Table 16-1.

Table 5-3: Reception performance for airborne receiving systems

Note.— Different equipment classes of Mode S extended squitter installations are
possible. The characteristics of the receiver associated with a given equipment class
are intended to be appropriate to support the required level of operational capability.
Equipment classes A0 through A3 are applicable to those Mode S extended
airborne installations that include a Mode S extended squitter transmission (ADS-
OUT) and reception (ADS-B IN) capability. Equipment classes B0 through B3 are
applicable to Mode S extended installations with only a transmission (ADS-B OUT)
capability and includes equipment classes applicable to airborne, surface vehicles and

fixed obstructions. Equipment classes C1 through C3 are applicable to Mode S
extended squitter ground receiving systems.
(2)
Message exchange function
(a)
The message exchange function shall include the 1090 MHz receiving antenna
and the radio equipment (receiver/ demodulator/decoder/data buffer) sub-
functions.
(b)
Message exchange functional characteristics. The airborne Mode S extended
squitter receiving system shall support the reception and decoding of all extended
squitter messages as listed in Table 16-1. The ground ADS-B extended squitter
receiving system shall, as a minimum, support the reception and decoding of all
of the extended squitter message types that convey information needed to support
the generation of the ADS-B reports of the types required by the client ATM
ground applications.
(c)
Required message reception performance. The airborne Mode S extended squitter
receiver/demodulation/ decoder shall employ the reception techniques and have
a receiver minimum trigger threshold level (MTL) as listed in Table 16-1 as a
function of the airborne receiver class. The reception technique and MTL for
extended squitter ground receiver shall be selected to provide the reception
performance (i.e. range and update rates) as required by the client ATM ground
applications.
(d)
Enhanced reception techniques. Class A1, A2 and A3 airborne receiving systems
shall include the following features to provide improved probability of Mode S
extended squitter reception
in the presence of multiple overlapping Mode A/C fruit and/ or in the presence
of an overlapping stronger Mode S fruit, as compared to the performance of
the standard reception technique required for Class A0 airborne receiving
systems:
(a) Improved Mode S extended squitter preamble detection.
(b)
Enhanced error detection and correction.
(c) Enhanced bit and confidence declaration techniques applied to the airborne
receiver classes as shown below:
(i)
Class A1 – Performance equivalent to or better than the use of
the “Centre Amplitude” technique.
(ii)
Class A2 – Performance equivalent to or better than the
use of the “Multiple Amplitude Samples” baseline technique, where at

least 8 samples are taken for each Mode S bit position and are used in the
decision process.
(iii)
Class A3 – Performance equivalent to or better than the
use of the “Multiple Amplitude Samples” baseline technique, where at
least 10 samples are taken for each Mode S bit position and are used in the
decision process.
Note 1.— The above enhanced reception techniques are as defined in RTCA DO-
260B/EUROCAE ED-102A, Appendix I.
Note 2.— The performance provided for each of the above enhanced reception
techniques when used in a high fruit environment (i.e. with multiple overlapping Mode
A/C fruit) is expected to be at least equivalent to that provided by the use of the
techniques described in RTCA DO-260A, Appendix I.
Note 3.— It is considered appropriate for ground extended squitter receiving systems
to employ the enhanced reception techniques equivalent to those specified for airborne
Class A2 or A3 receiving systems.
(3)
Report assembler function
(a)
The report assembler function shall include the message decoding, report
assembly, and output interface sub-functions.
(b)
When an extended squitter message is received, the message shall be decoded
and the applicable ADS-B report(s) of the types defined in sub paragraph1 (3)(c)
shall be generated within 0.5 seconds.
Note 1.— Two configurations of extended squitter airborne receiving systems, which
include the reception portion of the ADS-B message exchange function and the ADS-
B/TIS-B report assembly function, are allowed:
(a) Type I extended squitter receiving systems receive ADS-B and TIS-B messages
and produce application-specific subsets of ADS-B and TIS-B reports. Type I
extended squitter receiving systems are customised to the particular client
applications using ADS-B and TIS-B reports. Type I extended squitter receiving
systems may additionally be controlled by an external entity to produce
installation-defined subsets of the reports that those systems are capable of
producing.
(b) Type II extended squitter receiving systems receive ADS-B and TIS-B messages
and are capable of producing complete ADS-B and TIS-B reports in accordance
with the equipment class. Type II extended squitter receiving systems may be
controlled by an external entity to produce installation-defined subsets of the
reports that those systems are capable of producing.

Note 2.— Extended squitter ground receiving systems receive ADS-B messages and
produce either application-specific subsets or complete ADS-B reports based on the
needs of the ground service provider, including the client applications to be supported.
Note 3.— The extended squitter message reception function may be physically
partitioned into hardware separate from those that implement the report assembly
function.
(c) ADS-B REPORT TYPES
Note 1.— The ADS-B report refers to the restructuring of ADS-B message data
received from Mode S extended squitter broadcasts into various reports that can be
used directly by a set of client applications. Five ADS-B report types are defined by
the following subparagraphs for output to client applications. Additional information
on the ADS-B report contents and the applicable
mapping from extended squitter messages to ADS-B reports can be found in the
Technical provisions for Mode S Services and extended squitter (Doc 9871) and RTCA
DO-260B/EUROCAE ED-102A
Note 2.— The use of precision (e.g. GNSS UTC measured time) versus non-precision
(e.g. internal receiving system clock) time sources as the basis for the reported time of
applicability is described in Sub-paragraph (1)(3)(e).
(i)
State vector report. The state vector report shall contain time of
applicability, information about an airborne or vehicle’s current kinematic
state (e.g. position, velocity), as well as a measure of the integrity of the
navigation data, based on information received in airborne or ground
position, airborne velocity, identification and category,
aircraft
operational status and target state and status extended squitter messages.
Since separate messages are used for position and velocity, the time
of applicability shall be reported individually for the position related
report parameters and the velocity related report parameters. Also, the
state vector report shall include a time of applicability for the estimated
position and/or estimated velocity information (i.e. not based on a
message with updated position or velocity information) when such
estimated position and/or velocity information is included in the state
vector report.
Note.— Specific requirements for the customisation of this type of report may vary
according to the needs of the client applications of each participant (ground or
airborne). The state vector data is the most dynamic of the four ADS-B reports; hence,
the applications require frequent updates of the state vector to meet the required

accuracy for the operational dynamics of the typical airborne or ground operations of
airborne and surface vehicles.
(ii)
Mode status report. The mode status report shall contain time of
applicability and current operational information about the transmitting
participant, including airborne/ vehicle address, call sign, ADS-B version
number, airborne/vehicle length and width information, state vector
quality information, and other information based on information
received aircraft in operational status, target state and status aircraft
identification and category, airborne velocity and aircraft status extended
squitter messages. Each time that a mode status report is generated, the
report assembler function shall update the report time of applicability.
Parameters for which valid data is not available shall either be indicated as
invalid or omitted from the mode status report.
Note 1.— Specific requirements for the customisation of this type of report may vary
according to the needs of the client applications of each participant (ground or
airborne).
Note 2.— The age of the information being reported within the various data elements of a
mode status report may vary as a result of the information having been received within
different extended squitter messages at different times.
(iii)
Air referenced velocity report. Air referenced velocity reports shall be
generated when air referenced velocity information is received in airborne
velocity extended squitter messages. The air referenced velocity report
shall contain time of applicability, airspeed and heading information. Only
certain classes of extended squitter receiving systems, as defined in sub
paragraph 1(3)(e), are required to generate air referenced velocity reports.
Each time that an individual mode status report is generated, the report
assembly function shall update the report time of applicability.
Note 1.— The air referenced velocity report contains velocity information that is
received in airborne velocity messages along with additional information received in
airborne identification and category extended squitter messages. Air referenced
velocity reports are not generated when ground referenced velocity information is
being received in the airborne velocity extended squitter messages.
Note 2.— Specific requirements for the customisation of this type of report may vary according
to the needs of the client applications of each participant (ground or airborne).
(iv)
Resolution advisory (RA) report. The RA report shall contain time of
applicability and the contents of an active ACAS resolution advisory (RA)
as received in a Type=28 and Subtype=2 extended squitter message.

Note.— The RA report is only intended to be generated by ground receiving
subsystems when supporting a ground ADS-B client application(s) requiring active
RA information. An RA report will nominally be generated each time a Type=28,
Subtype=2 extended squitter message is received.
(v)
Target state report
Note.— The target state report will be generated when information is received in target
state and status messages, along with additional information received in airborne
identification and category extended squitter messages. The target state and status
message is defined in the Technical Provisions for Mode S Services and Extended
Squitter (Doc 9871). Specific requirements for the customisation of this type of report
may vary according to the needs of the client applications of each participant (ground
or airborne).
(d)
TIS-B Report Types
(i)
As TIS-B messages are received by airborne receiving systems, the
information shall be reported to client applications. Each time that an
individual TIS-B report is generated, the report assembly function shall
update the report time of applicability to the current time.
Note 1.— The TIS-B message formats are defined in the Technical Provisions for Mode
S Services and Extended Squitter (Doc 9871).
Note 2.— The TIS-B report refers to the restructuring of TIS-B message data received from
ground Mode S extended squitter broadcasts into reports that can be used by a set of
client applications. Two ADS-B report types are defined by the following
subparagraphs for output to client applications. Additional information on the TIS-B
report contents and the applicable mapping from extended squitter messages to ADS-
B reports can be found in the Technical Provisions for Mode S Services and Extended
Squitter (Doc 9871).
Note 3.— The use of precision (e.g. GNSS UTC measured time) versus non-precision (e.g.
internal receiving system clock) time sources as the basis for the reported time of
applicability is described in sub paragraph 1(3)(e).
(ii)
TIS-B target report. All received information elements, other than
position, shall be reported directly, including all reserved fields for the TIS-
B fine format messages and the entire message content of any received TIS-
B management message. The reporting format is not specified in detail,
except that the information content reported shall be the same as the
information content received.

(iii)
When a TIS-B position message is received, it is compared with tracks to
determine whether it can be decoded into target position (i.e. correlated to
an existing track). If the message is decoded into target position, a report
shall be generated within 0.5 seconds. The report shall contain the received
position information with a time of applicability, the most recently received
velocity measurement with a time of applicability, the estimated position
and velocity applicable to a common time of applicability, airborne/
vehicle address, and all other information in the received message. The
estimated values shall be based on the received position information and
the track history of the target.
(iv)
When a TIS-B velocity message is received, if it is correlated to a complete
track, a report shall be generated, within 0.5 seconds of the message
reception. The report shall contain the received velocity information with
a time of applicability, the estimated position and velocity applicable to a
common time of applicability, airborne/ vehicle address, and all other
information in the received message. The estimated values shall be based
on the received ground reference velocity information and the track
history of the target.
(v)
TIS-B management report. The entire message content of any received
TIS-B management message shall be reported directly to the client
applications. The
information content reported shall be the same as the information content
received.
(vi)
The contents of any received TIS-B management message shall be reported
bit-for-bit to the client applications.
(e)
Report time of applicability
The receiving system shall use a local source of reference time as the basis for
reporting the time of applicability, as defined for each specific ADS-B and TIS-B
report type.
(i)
Precision time reference. Receiving systems intended to generate ADS-
B and/or TIS-B reports based on the reception of surface position
messages, airborne position messages, and/or TIS-B messages shall use
GNSS UTC measured time for the purpose of generating the report time
applicability for the following cases of received messages:
(aa) version zero (0) ADS-B messages, as defined in sub paragraph 8(6)(b)
of the Schedule 4, when the navigation uncertainty category (NUC)
is 8 or 9; or

(bb) version one (1) or version two (2) ADS-B or TIS-B messages, as defined
in sub paragraph 8(6)(b) and 8(7) of the Schedule 4 respectively, when
the navigation integrity category (NIC) is 10 or 11;
UTC measured time data shall have a minimum range of 300 seconds and a
resolution of 0.0078125 (1/128) seconds.
(ii)
Non-precision local time reference
(aa) For receiving systems not intended to generate ADS-B and/or TIS-B
reports based on reception of ADS-B or TIS-B messages meeting the
NUC or NIC criteria as indicated in sub paragraph(3)(e)(i) a non-
precision time source shall be allowed. In such cases, where there is no
appropriate precision time source available, the receiving system shall
establish an appropriate internal clock or counter having a maximum
clock cycle or count time of 20 milliseconds. The established cycle or
clock count shall have a minimum range of 300 seconds and a resolution
of 0.0078125 (1/128) seconds.
Note.— The use of a non-precision time reference as described above is intended to
allow the report time of applicability to accurately reflect the time intervals applicable
to reports within a sequence. For example, the applicable time interval between state
vector reports could be accurately determined by a client application, even though the
absolute time (e.g. UTC measured time) would not be indicated by the report.
(f)
REPORTING REQUIREMENTS
(i)
Reporting requirements for Type I Mode S extended squitter airborne
receiving systems. As a minimum, the report assembler function
associated with Type I Mode S extended squitter receiving systems, as
defined in sub paragraph 1(3), shall support that subset of ADS-B and
TIS-B reports and report parameters, that are required by the specific
client applications being served by that receiving system.

(ii)
Reporting requirements for Type II Mode S extended squitter airborne
receiving systems. The report assembler function associated with Type II
receiving systems, as defined in sub paragraph 1(3),, shall generate ADS-
B and TIS-B reports according to the class of the receiving system as
shown in Table 16-2 when the prerequisite ADS-B and/or TIS-B
messages are being received.

Table 16-2: Mode S extended squitter airborne receiving system reporting requirements

Receiver
class
Minimum ADS-B reporting
requirements
Minimum TIS-B reporting
requirements
A0
(Basic VFR)
ADS-B state vector report and
ADS-B mode status report
TIS-B state report and
TIS-B management report
A1
(Basic IFR)
ADS-B state vector
report and
ADS-B mode status
report and
ADS-B air referenced velocity report (ARV)
TIS-B state report and
TIS-B management report
A2
(Enhanced IFR)
ADS-B state vector
report and
ADS-B mode status
report and
ADS-B ARV report
and
ADS-B target state report
TIS-B state report and
TIS-B management report

A3
(Extended
capability)
ADS-B state vector
report and
ADS-B mode status
report and
ADS-B ARV report
and
ADS-B target state report
TIS-B state report and
TIS-B management report

(iii)
Reporting requirements for Mode S extended squitter ground receiving
systems. As a minimum, the report assembler function associated with
Mode S extended squitter ground receiving systems, as defined sub
paragraph 1(3),, shall support that subset of ADS-B reports and report
parameters, that are required by the specific client applications being
served by that receiving system.

(4)
Interoperability

The Mode S extended squitter receiving system shall provide interoperability between the
different versions of extended squitter ADS-B message formats.
Note 1.— All defined ADS-B versions and their corresponding message formats are
contained in the Technical Provisions for Mode S Services and Extended Squitter (Doc
9871) and are identified by
a version number.

Note 2.— ADS-B message formats are defined with backward compatibility with
previous versions. An extended squitter receiver can recognize and decode signals of
its own version, as well as the message formats from lower versions. The receiver,
however, can decode the portion of messages received from a higher version
transponder according to its own capability.

(a)
INITIAL MESSAGE DECODING

The Mode S extended squitter receiving system shall, upon acquiring a new ADS-B target,
initially apply the decoding provisions applicable to version 0 (zero) ADS-B messages until or

unless an aircraft operational status message is received indicating that a higher version message
format is in use.

(b)
APPLYING VERSION NUMBER

The Mode S extended squitter receiving system shall decode the version number information
conveyed in the aircraft operational status message and shall apply the corresponding decoding
rules for the reported version, up to the highest version supported by the receiving system, for
the decoding of the subsequent extended squitter ADS-B messages from that specific aircraft or
vehicle.

(c)
HANDLING OF RESERVED MESSAGE SUBFIELDS

The Mode S extended squitter receiving system shall ignore the contents of any
message subfield defined as reserved.

Note.— This provision supports interoperability between message versions by
allowing the definition of additional parameters that will be ignored by earlier receiver
versions and correctly decoded by newer receiver versions.

Note 1.— Specific MTL is referenced to the signal level at the output terminal of the
antenna, assuming a passive antenna. If electronic amplification is integrated into the
antenna assembly, then the MTL is referenced at the input to the amplifier. For Class
A3 receivers, a second performance level is defined at a received signal level of –87
dBm where 15 per cent of the messages are to be successfully received. MTL values
refer to reception under non-interference conditions.
Note 2.— The extended squitter receiver reception techniques are defined in sub
paragraph 1(2)(d) of schedule 16. “Standard” reception techniques refer to the
baseline techniques, as required for ACAS 1 090 MHz receivers, that are intended to
handle single overlapping Mode A/C fruit. “Enhanced” reception techniques refer to
techniques intended to provide improved reception performance in the presence of
multiple overlapping Mode A/C fruit and improved decoder retriggering in the
presence of overlapping stronger Mode S fruit. The requirements for the enhanced

reception techniques that are applicable to the specific airborne receiver classes are
defined in sub paragraph 1(2)(d) of
schedule 16.
