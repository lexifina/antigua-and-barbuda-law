FIGURES FOR SCHEDULE 11

Figure 11-1 CIDIN Protocol Levels

Figure 11-2 CIDIN Terminology

SCHEDULE 12: A WORLDWIDE SCHEME FOR THE ALLOCATION, ASSIGNMENT
AND APPLICATION OF AIRCRAFT ADDRESSES

Regulation 39

(1) GENERAL

(a) Global communications, navigation and surveillance systems shall use an
individual aircraft address composed of 24 bits. At any one time, no address shall
be assigned to more than one aircraft. The assignment of aircraft addresses requires
a comprehensive scheme providing for a balanced and expandable distribution of
aircraft addresses applicable worldwide.

(2) DESCRIPTION OF THE SCHEME

(a) Table 12-1 provides for blocks of consecutive addresses available to States for
assignment to aircraft. Each block is defined by a fixed pattern of the first 4, 6, 9,
12 or 14 bits of the 24-bit address. Thus, blocks of different sizes (1 048 576, 262
144, 32 768, 4 096 and 1 024 consecutive addresses, respectively) are made
available.

(3) MANAGEMENT OF THE SCHEME

(a) The International Civil Aviation Organization (ICAO) shall administer the scheme
so that appropriate international distribution of aircraft addresses can be
maintained.

(4) ALLOCATION OF AIRCRAFT ADDRESSES

(a) Blocks of aircraft addresses shall be allocated by ICAO to the State of Registry or
common mark registering authority. Address allocations to States shall be as
shown in Table 12-1.

(b) A State of Registry or common mark registering authority shall notify ICAO when
allocation to that State of an additional block of addresses is required for
assignment to aircraft.

(c) In the future management of the scheme, advantage shall be taken of the
blocks of aircraft addresses not yet allocated. These spare blocks shall be
distributed on the basis of the relevant ICAO region:

Addresses starting with bit combination 00100: AFI region
Addresses starting with bit combination 00101: SAM region
Addresses starting with bit combination 0101: EUR and NAT regions
Addresses starting with bit combination 01100: MID region
Addresses starting with bit combination 01101: ASIA region
Addresses starting with bit combination 1001: NAM and PAC regions
Addresses starting with bit combination 111011: CAR region
In addition, aircraft addresses starting with bit combinations 1011, 1101 and 1111
have been reserved for future use.

(d) Any future requirement for additional aircraft addresses shall be accommodated
through coordination between ICAO and the States of Registry or common mark
registering authority concerned. A request for additional aircraft addresses shall
only be made by a registering authority when at least 75 per cent of the number of
addresses already allocated to that registering authority have been assigned to
aircraft.

(e) ICAO shall allocate blocks of aircraft addresses to non-Contracting States upon
request.

(5) ASSIGNMENT OF AIRCRAFT ADDRESSES

(a) Using its allocated block of addresses, the State of Registry or common mark
registering authority shall assign an individual aircraft address to each suitably
equipped aircraft entered on a national or international register (Table 12-1).

Note.— For an aircraft delivery, the aircraft operator is expected to inform the airframe
manufacturer of an address assignment. The airframe manufacturer or other organization
responsible for a delivery flight is expected to ensure installation of a correctly assigned
address supplied by the State of Registry or common mark registering authority.
Exceptionally, a temporary address may be supplied under the arrangements detailed in
Paragraph 7.

(b) Aircraft addresses shall be assigned to aircraft in accordance with the following
principles:

a) at any one time, no address shall be assigned to more than one aircraft
with the exception of aerodrome surface vehicles on surface movement
areas. If such exceptions are applied by the State of Registry, the vehicles
which have been allocated the same address shall not operate on
aerodromes separated by less than 1 000 km;

b) only one address shall be assigned to an aircraft, irrespective of the
composition of equipment on board. In the case when a removable
transponder is shared by several light aviation aircraft such as balloons or
gliders, it shall be possible to assign a unique address to the removable
transponder. The registers 0816, 2016, 2116, 2216 and 2516 of the removable
transponder shall be correctly updated each time the removable
transponder is installed in any aircraft;

c) the address shall not be changed except under exceptional circumstances and
shall not be changed during flight;

d) when an aircraft changes its State of Registry, the new registering State
shall assign the aircraft a new address from its own allocation address
block, and the old aircraft address shall be returned to the allocation
address block of the State that previously registered the aircraft;

e) the address shall serve only a technical role for addressing and
identification of aircraft and shall not be used to convey any specific
information; and

f)
the addresses composed of 24 ZEROS or 24 ONES shall not be assigned to
aircraft.

(i) Any method used to assign aircraft addresses should ensure
efficient use of the entire address block that is allocated to that
State.

(6) APPLICATION OF AIRCRAFT ADDRESSES

(a)  The aircraft addresses shall be used in applications which require the routing of
information to or from individual suitably equipped aircraft.

Note 1.— Examples of such applications are the aeronautical telecommunication network
(ATN), SSR Mode S and airborne collision avoidance system (ACAS).

Note 2.— This Standard does not preclude assigning the aircraft addresses for special
applications associated with the general applications defined therein. Examples of such
special applications are the utilization of the 24-bit address in a pseudo-aeronautical earth
station to monitor the aeronautical mobile-satellite service ground earth station and in the
fixed Mode S transponders (reporting the on-the-ground status as specified in Annex 10,
Volume IV, 3.1.2.6.10.1.2) to monitor the Mode S ground station operation. Address
assignments for special applications are to be carried out in conformance with the procedure
established by the State to manage the 24-bit address assignments to aircraft.

(b) An address consisting of 24 ZEROs shall not be used for any application.

(7) ADMINISTRATION OF THE TEMPORARY AIRCRAFT ADDRESS ASSIGNMENTS

(a) Temporary addresses shall be assigned to aircraft in exceptional circumstances,
such as when operators have been unable to obtain an address from their
individual States of Registry or Common Mark Registering Authority in a timely
manner. ICAO shall assign temporary addresses from the block “ICAO1” shown
in Table 12-1.

(b) When requesting a temporary address, the aircraft operator shall supply to ICAO:
aircraft identification, type and make of aircraft, name and address of the operator,
and an explanation of the reason for the request.

(i) Upon issuance of the temporary address to the aircraft operators, ICAO
shall inform the State of Registry of the issuance of the temporary
address, reason and duration.

(c) The aircraft operator shall:

a) inform the State of Registry of the temporary assignment and reiterate the
request for a permanent address; and

b) inform the airframe manufacturer.

(d) When the permanent aircraft address is obtained from the State of Registry, the
operator shall:

a) inform ICAO without delay;

b) relinquish his/her temporary address; and

c) arrange for encoding of the valid unique address within 180 calendar days.

(e) If a permanent address is not obtained within one year, the aircraft operator shall
reapply for a new temporary aircraft address. Under no circumstances shall a
temporary aircraft address be used by the aircraft operator for over one year.

Table 12-1.  Allocation of aircraft addresses to States

Note.— The left-hand column of the 24-bit address patterns represents the most significant bit
(MSB) of the address.

SCHEDULE 13: HF DATA LINK PROTOCOL

Regulation 43

The HFDL protocol shall consist of a physical layer, a link layer, and a subnetwork layer, as
specified below.

Note.— The HFDL protocol is a layered protocol and is compatible with the open systems
interconnection (OSI) reference model. It permits the HFDL to function as an aeronautical
telecommunication network (ATN)-compatible subnetwork. The details of the protocol are
described in the Manual on HF Data Link (Doc 9741).

(1) Physical layer RF characteristics

The aircraft and ground stations shall access the physical medium operating in simplex
mode.

(a) FREQUENCY BANDS

HFDL installations shall be capable of operating at any single sideband
(SSB) carrier (reference) frequency available to the aeronautical mobile
(R) service in the band 2.8 to 22 MHz, and in compliance with the relevant
provisions of the Radio Regulations.

(b) CHANNELS

Channel utilization shall be in conformity with the table of carrier
(reference) frequencies of Appendix 27 to the ITU Radio Regulations.

(c) TUNING

The equipment shall be capable of operating on integral multiples of 1 kHz.
(d) SIDEBAND

The sideband used for transmission shall be on the higher side of its carrier
(reference) frequency.
(e) MODULATION

HFDL shall employ M-ary phase shift keying (M-PSK) to modulate the
radio frequency carrier at the assigned frequency. The symbol rate shall
be 1 800 symbols per second ±10 parts per million (i.e. 0.018 symbols per
second). The value of M and the information data rate shall be as specified
in Table 14-2 of Schedule 14.

(i) M-PSK CARRIER

The M-PSK carrier expressed mathematically shall be defined as:

s(t) = AΣ(p(t-kT)cos[2πf0t + φ(k)]), k = 0, 1 . . . , N-1
where:
N
=
number of M-PSK symbols in transmitted physical
layer protocol data unit (PPDU)
s(t) = analog waveform or signal at time t
A
=
peak amplitude
f0
=
SSB carrier (reference) + 1 440 Hz
T
 =
M-PSK symbol period (1/1 800 s)
φ (k)
=
phase of kth M-PSK symbol
p(t-kT) =
pulse shape of kth M-PSK symbol at time t.

Note.— The number of M-PSK symbols sent, N, defines the length (duration = NT
seconds) of the PPDU. These parameters are defined in the Manual on HF Data Link (Doc
9741).

(ii) PULSE SHAPE

The pulse shape, p(t), shall determine the spectral distribution of
the transmitted signal. The Fourier transform of the pulse shape,
P(f), shall be defined by:

P(f) = 1,

if 0 < |f| < (1 – b)/2T
P(f) = cos {π(2|f|T – 1 + b)/4b},  if (1 – b)/2T < |f| < (1 + b)/2T P(f)
= 0,

if |f| > (1 + b)/2T

where the spectral roll-off parameter, b = 0.31, has been chosen
so that the –20 dB points of the signal are at SSB carrier
(reference) + 290 Hz and SSB carrier (reference) + 2 590 Hz and
the peak-to-average power ratio of the waveform is less than 5
dB.

(f) TRANSMITTER STABILITY

The basic frequency stability of the transmitting function shall be better than:

a) ±20 Hz for HFDL aircraft station subsystems; and

b) ±10 Hz for HFDL ground station subsystems.

(g) RECEIVER STABILITY

The basic frequency stability of the receiving function shall be such that,
with the transmitting function stability specified in Sub-paragraph (1)(f), the
overall frequency difference between ground and airborne functions
achieved in service does not exceed 70 Hz.

(h) PROTECTION

A 15 dB desired to undesired (D/U) signal ratio shall apply for the
protection of co-channel assignments for HFDL as follows:

a) data versus data;

b) data versus voice; and

c) voice versus data.

(i) CLASS OF EMISSION

The class of emission shall be 2K80J2DEN.

(j) ASSIGNED FREQUENCY

The HFDL assigned frequency shall be 1 400 Hz higher than the SSB carrier
(reference) frequency.

Note.— By convention, the HFDL assigned frequency is offset from the SSB carrier
(reference) frequency by 1 400 Hz. The HFDL M-PSK carrier of the digital modulation is
offset from the SSB carrier (reference) frequency by 1 440 Hz. The digital modulation is fully
contained within the same overall channel bandwidth as the voice signal and complies with
the provisions of Appendix 27 to the ITU Radio Regulations.

(k) EMISSION LIMITS

For HFDL aircraft and ground station transmitters, the peak envelope
power (Pp) of any emission on any discrete frequency shall be less than
the peak envelope power (Pp) of the transmitter in accordance with the
following (see Figure 11-1):

a) on any frequency between 1.5 kHz and 4.5 kHz lower than
the HFDL assigned frequency, and on any frequency between

1.5 kHz and 4.5 kHz higher than the HFDL assigned
frequency: at least 30 dB;

b) on any frequency between 4.5 kHz and 7.5 kHz lower than
the HFDL assigned frequency, and on any frequency between
4.5 kHz and 7.5 kHz higher than the HFDL assigned
frequency: at least 38 dB; and

c) on any frequency lower than 7.5 kHz below the HFDL
assigned frequency and on any frequency higher than
7.5 kHz above the HFDL assigned frequency:

1) HFDL aircraft station transmitters: 43 dB;

2) HFDL ground station transmitters up to and
including 50 W: [43 + 10 log10 Pp(W)] dB; and
3) HFDL ground station transmitters more than 50
W: 60 dB.

(l) POWER
(i) Ground station installations. The peak envelope power (Pp) supplied
to the antenna transmission line shall not exceed a maximum value of
6 kW as provided for in Appendix 27 of the Radio Regulations.

(ii) Aircraft station installations. The peak envelope power supplied to
the antenna transmission line shall not exceed 400 W, except as
provided for in Appendix 27/62 of the Radio Regulations.

(m) UNDESIRED SIGNAL REJECTION

For HFDL aircraft and ground station receivers, undesired input signals
shall be attenuated in accordance with the following:

a) on any frequency between fc and (fc – 300 Hz), or between (fc +
2 900 Hz) and (fc + 3 300 Hz): at least 35 dB below the peak of

the desired signal level; and

b) on any frequency below (fc – 300 Hz), or above (fc + 3 300
Hz): at least 60 dB below the peak of the desired signal level,

where fc is the carrier (reference) frequency.

(n) RECEIVER RESPONSE TO TRANSIENTS

(i) The receiving function should recover from an instantaneous increase
in RF power at the antenna terminal of 60 dB within 10 milliseconds.
The receiving function should recover from an instantaneous decrease
in RF power at the antenna terminal of 60 dB within 25 milliseconds.

(2) Physical layer functions

(a) FUNCTIONS

The functions provided by the physical layer shall include the following:

a) transmitter and receiver control;

b) transmission of data; and

c) reception of data.

(b) TRANSMITTER AND RECEIVER CONTROL

The HFDL physical layer shall implement the transmitter/receiver
switching and frequency tuning as commanded by the link layer. The
physical layer shall perform transmitter keying on demand from the link
layer to transmit a packet.

(i) TRANSMITTER TO RECEIVER TURNAROUND TIME

The transmitted power level shall decay at least by 10 dB within
100 milliseconds after completing a transmission. An HFDL
station subsystem
shall be capable of receiving and
demodulating, with nominal performance, an incoming signal
within 200 milliseconds of the start of the subsequent receive slot.

(ii) RECEIVER TO TRANSMITTER TURNAROUND TIME

An HFDL station subsystem shall provide nominal output power
within plus or minus 1 dB to the antenna transmission line within
200 milliseconds of the start of the transmit slot.

(c)TRANSMISSION OF DATA

Transmission of data shall be accomplished using a time division multiple
access (TDMA) technique. The HFDL data link ground station
subsystems shall maintain TDMA frame and slot synchronization for the
HFDL system. To ensure that slot synchronization is maintained, each HF
data link modulator shall begin outputting a pre-key segment at the
beginning of a time slot plus or minus 10 milliseconds.

(i) TDMA STRUCTURE

Each TDMA frame shall be 32 seconds. Each TDMA frame shall be
divided into thirteen equal duration slots as follows:

a) the first slot of each TDMA frame shall be reserved for
use by the HFDL ground station subsystem to broadcast
link management data in SPDU packets; and

b) the remaining slots shall be designated either as uplink
slots, downlink slots reserved for specific HFDL aircraft
station subsystems, or as downlink random access slots
for use by all HFDL aircraft station subsystems on a

contention basis. These TDMA slots shall be assigned
on a dynamic basis using a combination of reservation,
polling and random access assignments.

(ii) BROADCAST

The HFDL ground station subsystem shall broadcast a squitter
protocol data unit (SPDU) every 32 seconds on each of its
operating frequencies.

Note.— Details on the TDMA frame and slot structures, pre-key segment, data
structures, including the SPDU, are contained in the Manual on HF Data Link (Doc 9741).

(d) RECEPTION OF DATA

(i) FREQUENCY SEARCH

Each HFDL aircraft station shall automatically search the assigned
frequencies until it detects an operating frequency.

(ii) RECEPTION OF PPDUS

The HF data link receiver shall provide the means to detect,
synchronize, demodulate and decode PPDUs modulated
according to the waveform defined in Sub-paragraph (1)(e), subject
to the following distortion:

a) the 1 440 Hz audio carrier offset by plus or minus 70 Hz;

b) discrete and/or diffuse multipath distortion with up to 5 ms
multipath spread;

c) multipath amplitude fading with up to 2 Hz two-sided RMS
Doppler spread and Rayleigh statistics; and

d) additive Gaussian and broadband impulsive noise with
varying amplitude and random arrival times.

Note.— Reference CCIR Report 549-2.

(iii) DECODING OF PPDUS

Upon receipt of the preamble segment the receiver shall:

a) detect the beginning of a burst of data;

b) measure and correct the frequency offset
between the transmitter and receiver due to
Doppler shift and transmitter/receiver frequency
offsets;

c) determine the data rate and interleaver settings to use
during data demodulation;

d) achieve M-PSK symbol synchronization; and

e) train the equalizer.

(iv) SYNCHRONIZATION

Each HFDL aircraft station subsystem shall synchronize its slot
timing to that of its corresponding ground station with respect
to the reception time of the last received SPDU.

(v) SPECIFIED PACKET ERROR RATE PERFORMANCE

(aa) The number of HFDL media access protocol data units
(MPDUs) received with one or more bit errors shall not
exceed 5 per cent of the total number of MPDUs

received, when using a 1.8 second interleaver and under
the signal- in-space conditions shown in Table 14-3.

(bb) The number of HFDL MPDUs received with one or more
bit errors shall not exceed 5 per cent of the total number of
MPDUs received, when using a 1.8 second interleaver
under the conditions shown in Table 14-3a.

(3) Link layer

Note.— Details on link layer functions are contained in the Manual on HF Data Link (Doc
9741).

The link layer shall provide control functions for the physical layer, link management and
data service protocols.
(a) CONTROL FUNCTIONS

The link layer shall pass commands for frequency tuning, transmitter
keying and transmitter/receiver switching to the physical layer.

(b) LINK MANAGEMENT

The link layer shall manage TDMA slot assignments, log-on and log-off
procedures, ground station and aircraft station TDMA synchronization,
and other functions necessary, taking into account message priority, for
the establishment and maintenance of communications.

(c) DATA SERVICE PROTOCOLS

The link layer shall support a reliable link service (RLS) protocol and a direct
link service (DLS) protocol.

(i) RLS

The RLS protocol shall be used to exchange acknowledged user data
packets between aircraft and ground peer link layers.

(ii) DLS

The DLS protocol shall be used to broadcast unsegmented uplink
high frequency network protocol data units (HFNPDUs) and
other HFNPDUs not requiring automatic retransmission by the
link layer.
(4) Subnetwork layer

Note.— Details on subnetwork layer protocols and services are contained in the Manual on
HF Data Link (Doc 9741).

(a) PACKET DATA

The HFDL subnetwork layer in the HFDL aircraft station subsystem and
HFDL ground station subsystem shall provide connection-oriented
packet data service by establishing subnetwork connections between
subnetwork service users.

(b) CONNECTIVITY NOTIFICATION SERVICE

The HFDL subnetwork layer in the HFDL aircraft station subsystem shall
provide the additional connectivity notification service by sending
connectivity notification event messages to the attached ATN router.

(i) CONNECTIVITY NOTIFICATION EVENT MESSAGES

The connectivity notification service shall send connectivity
notification event messages to the attached ATN router through
the subnetwork access function.

(c) HFDL SUBNETWORK LAYER FUNCTIONS

The HFDL subnetwork layer in both the HFDL aircraft station subsystem
and HFDL ground station subsystem shall include the following three
functions:

a) HFDL subnetwork dependent (HFSND) function;

b) subnetwork access function; and

c) interworking function.

(i) HFSND FUNCTION

The HFSND function shall perform the HFSND protocol between
each pair of HFDL aircraft station subsystems and HFDL ground
station subsystems by exchanging HFNPDUs. It shall perform the
HFSND protocol aircraft function in the HFDL aircraft station
subsystem and the HFSND protocol ground function in the HFDL
ground station subsystem.

(ii) SUBNETWORK ACCESS FUNCTION

The subnetwork access function shall perform the ISO 8208
protocol between the HFDL aircraft station subsystem or HFDL
ground station subsystem and the attached routers by exchanging
ISO 8208 packets. It shall perform the ISO 8208 DCE function in
the HFDL aircraft station subsystem and the HFDL ground
station subsystem.
(iii) INTERWORKING FUNCTION

The interworking function shall provide the necessary
harmonization functions between the HFSND, the subnetwork
access and the connectivity notification functions.

SCHEDULE 14: TABLES AND FIGURES FOR PART X

(PART X)

Table 14-1.  Transfer delays

Table 14-2.  Value of M and information data rate

Note.— When M equals the value 2, the data rate may be 300 or 600
bits per second as determined by the channel coding rate. The value of M
may change from one data transmission to another depending on the data
rate selected. The channel coding rate is described in the Manual on HF
Data Link (Doc 9741).

Table 14-3.  HF signal-in-space conditions

Table 14-3a.  HF signal-in-space conditions

Figure 14-1. Required spectrum limits (in terms of peak power) for
HFDL aircraft and ground station transmitters

SCHEDULE 15: UNIVERSAL ACCESS TRANSCEIVER (UAT)

(1) OVERALL SYSTEM CHARACTERISTICS

Regulation 45

(1) UAT overall system characteristics of aircraft and ground stations

(a) TRANSMISSION FREQUENCY

The transmission frequency shall be 978 MHz.

(b) FREQUENCY STABILITY

The radio frequency of the UAT equipment shall not vary more than ±0.002 per cent
(20 ppm) from the assigned frequency.

(c) TRANSMIT POWER

(i) TRANSMIT POWER LEVELS

UAT equipment shall operate at one of the power levels shown in Table 15-1.

(ii) MAXIMUM POWER

The maximum equivalent isotropically radiated power (EIRP) for a UAT
aircraft or ground station shall not exceed +58 dBm.

(iii) TRANSMIT MASK

The spectrum of a UAT ADS-B message transmission modulated with
pseudorandom message data blocks (MDB) shall fall within the limits
specified in Table 15-2 when measured in a 100 kHz bandwidth.

(d) SPURIOUS EMISSIONS

Spurious emissions shall be kept at the lowest value which the state of the technique
and the nature of the service permit.

(e) POLARIZATION

The design polarization of emissions shall be vertical.

(f) TIME/AMPLITUDE PROFILE OF UAT MESSAGE TRANSMISSION

The time/amplitude profile of a UAT message transmission shall meet the following
requirements, in which the reference time is defined as the beginning of the first bit
of the synchronization sequence (see (4)(a)(i), 4(b)(i)) appearing at the output port
of the equipment.

Notes.—

1. All power requirements for subparagraphs “a” through “f” below apply to the PMP.
For installations that support transmitter diversity, the RF power output on the non-selected
antenna port should be at least 20 dB below the level on the selected port.

2. All power requirements for subparagraphs “a” and “f” assume a 300 kHz
measurement bandwidth. All power requirements for subparagraphs “b”, “c”, “d” and “e”
assume a 2 MHz measurement bandwidth.

3. The beginning of a bit is 1/2 bit period prior to the optimum sample point.

4. These requirements are depicted graphically in Figure 12-2.

a)
Prior to 8 bit periods before the reference time, the RF output power at
the PMP shall not exceed –80 dBm.

Note.— This unwanted radiated power restriction is necessary to ensure that the UAT transmitting

subsystem does not prevent closely located UAT receiving equipment on
the same aircraft from meeting its requirements. It assumes that the isolation
between transmitter and receiver equipment at the PMP exceeds 20 dB.

b) Between 8 and 6 bit periods prior to the reference time, the RF output power
at the PMP shall remain at least 20 dB below the minimum power
requirement for the UAT equipment class.

Note.— Guidance on definition of UAT equipment classes will be
provided in Part II of the Manual on the Universal Access Transceiver (UAT)
(Doc 9861) (in preparation).

c)
During the Active state, defined as beginning at the reference time and
continuing for the duration of the message, the RF output power at the PMP
shall be greater than or equal to the minimum power requirement for the
UAT equipment class.

d) The RF output power at the PMP shall not exceed the maximum power for
the UAT equipment class at any time during the Active state.

e)  Within 6 bit periods after the end of the Active state, the RF output power
at the PMP shall be at a level at least 20 dB below the minimum power
requirement for the UAT equipment class.

f) Within 8 bit periods after the end of the Active state, the RF output power at
the PMP shall fall to a level not to exceed –80 dBm.

Note.— This unwanted radiated power restriction is necessary to ensure that the
transmitting subsystem does not prevent closely located UAT receiving equipment on
the same aircraft from meeting its requirements. It assumes that the isolation between
transmitter and receiver equipment at the PMP exceeds 20 dB.
(2) Mandatory carriage requirements

Requirements for mandatory carriage of UAT equipment shall be made on the basis of
regional air navigation agreements which specify the airspace of operation and the
implementation timescales for the carriage of equipment, including the appropriate lead
time.

Note.— No changes will be required to aircraft systems or ground systems operating solely
in regions not using UAT.

(2) SYSTEM CHARACTERISTICS OF THE GROUND INSTALLATION

Regulation 46

(1) Ground station transmitting function

(a) GROUND STATION TRANSMITTER POWER

(i) The effective radiated power shall be such as to provide a field
strength of at least 280 microvolts per metre (minus 97 dBW/m2)
within the service volume of the facility on the basis of free-space
propagation.

Note.— This is determined on the basis of delivering a –91 dBm (corresponds to 200
microvolts per metre) signal level at the PMP (assuming an omnidirectional antenna). The
280 µV/m recommendation corresponds to the delivery of a -88 dBm signal level at the PMP
of the receiving equipment. The 3 dB difference between –88 dBm and –91 dBm provides
margin for excess path loss over free-space propagation.

(2) Ground station receiving function

Note.— An example ground station receiver is discussed in Section 2.5 of Part II of the
Manual on the Universal Access Transceiver (UAT) (Doc 9861), with UAT air-to-ground

performance estimates consistent with use of that receiver provided in Appendix B of that
manual.

(3) SYSTEM CHARACTERISTICS OF THE AIRCRAFT INSTALLATION

Regulation 47

(1) Aircraft transmitting function

(a) TRANSMITTER POWER

The effective radiated power shall be such as to provide a field
strength of at least 225 microvolts per metre (minus 99 dBW/m2) on
the basis of free-space propagation, at ranges and altitudes appropriate to
the operational conditions pertaining to the areas over which the aircraft
is operated. Transmitter power shall not exceed 54 dBm at the PMP.

Note 1.— The above field strength is determined on the basis of delivering a –93 dBm
(corresponds to 160 microvolts per metre) signal level at the PMP (assuming an
omnidirectional antenna). The 3 dB difference between 225 µV/m and 160 µV/m provides
margin for excess path loss over free-space propagation when receiving a long UAT ADS-B
message. A 4 dB margin is provided when receiving a basic UAT ADS-B message.

Note 2.—Various aircraft operations may have different air-air range requirements
depending on the intended ADS-B function of the UAT equipment. Therefore different
installations may operate at different power levels (see 12.1.2.3.1).

(2) Receiving function

(a) RECEIVER SENSITIVITY

(i) LONG UAT ADS-B MESSAGE AS DESIRED SIGNAL

A desired signal level of –93 dBm applied at the PMP shall
produce a rate of successful message reception (SMR) of 90 per
cent or better under the following conditions:

a) When the desired signal is of nominal modulation
(i.e. FM deviation is 625 kHz) and at the
maximum signal frequency offsets, and subject to
relative Doppler shift at ±1 200 knots;

b) When the desired signal is of maximum
modulation distortion allowed in 12.4.3, at the
nominal transmission frequency ±1 parts per million
(ppm), and subject to relative Doppler shift at ±1 200
knots.

Note. — The receiver criteria for successful message reception of UAT ADS-B
messages are provided in Section 4 of Part I of the Manual on the Universal Access
Transceiver (UAT) (Doc 9861).

(ii) BASIC UAT ADS-B MESSAGE AS DESIRED SIGNAL

A desired signal level of –94 dBm applied at the PMP shall
produce a rate of SMR of 90 per cent or better under the
following conditions:

a) When the desired signal is of nominal modulation
(i.e. FM deviation is 625 kHz) and at the
maximum signal frequency offsets, and subject to
relative Doppler shift at ±1 200 knots;

b) When the desired signal is of maximum
modulation distortion allowed in P a r a g r a p h
( 3 ) , at the nominal transmission frequency ±1
ppm, and subject to relative Doppler shift at ±1 200
knots.

Note.— The receiver criteria for successful message reception of UAT ADS-B
messages are provided in Section 4 of Part I of the Manual on the Universal Access
Transceiver (UAT) (Doc 9861).

(iii) UAT GROUND UPLINK MESSAGE AS DESIRED SIGNAL

A desired signal level of –91 dBm applied at the PMP shall
produce a rate of an SMR of 90 per cent or better under the
following conditions:

a) When the desired signal is of nominal modulation
(i.e. FM deviation is 625 kHz) and at the
maximum signal frequency offsets, and subject to
relative Doppler shift at ±850 knots;

b) When the desired signal is of maximum
modulation distortion allowed in P a r a g r a p h
( 3 ) , at the nominal transmission frequency ±1
ppm, and subject to relative Doppler shift at ±850
knots.

Notes.—

1. The receiver criteria for successful message reception of UAT ground uplink
messages are provided in Section 4 of Part I of the Manual on the Universal Access
Transceiver (UAT) (Doc 9861) (in preparation).

2. This requirement ensures the bit rate accuracy supporting demodulation in the
UAT equipment is adequate to properly receive the longer UAT ground uplink
message.

(b) RECEIVER SELECTIVITY

Notes.—

1. The undesired signal used is an unmodulated carrier applied at the frequency offset.

2. This requirement establishes the receiver’s rejection of the off-channel energy.

3. It is assumed that ratios in between the specified offsets will fall near the interpolated
value.

4. The desired signal used is a UAT ADS-B long message at -90 dBm at the PMP,
to be received with a 90 per cent successful message reception rate.

5. The tolerable co-channel continuous wave interference power level for aircraft
UAT receivers is assumed to be -101 dBm or less at the PMP.

6. See Section 2.4.2 of Part II of the Manual on the Universal Access Transceiver
(UAT) (Doc 9861) for a discussion of when a high-performance receiver is
desirable.

a) Standard UAT receivers shall meet the selectivity
characteristics given in Table 15-3.

b) High-performance receivers shall meet the more stringent
selectivity characteristics given in Table 15-4.

Note.— See Section 2.4.2 of Part II of the Manual on the Universal Access Transceiver
(UAT) (Doc 9861) for guidance material on the implementation of high-performance receivers.

(c) RECEIVER DESIRED SIGNAL DYNAMIC RANGE

The receiver shall achieve a successful message reception rate
for long ADS-B messages of 99 per cent or better when the
desired signal level is between –90 dBm and –10 dBm at the
PMP in the absence of any interfering signals.

Note.— The value of –10 dBm represents 120-foot separation from an aircraft
transmitter transmitting at maximum allowed power.
(d) RECEIVER TOLERANCE TO PULSED INTERFERENCE

Note.— All power level requirements in this section are referenced to the PMP.

a) For Standard and High-Performance receivers the
following requirements shall apply:

1) The receiver shall be capable of achieving 99 per
cent SMR of long UAT ADS-B messages when the
desired signal level is between –90 dBm and –10
dBm when subjected to DME interference under
the following conditions: DME pulse pairs at a
nominal rate of 3 600 pulse pairs per second at
either 12 or 30 microseconds pulse spacing at a
level of –36 dBm for any 1 MHz DME channel
frequency between 980 MHz and 1 213 MHz
inclusive.

2) Following a 21 microsecond pulse at a level of
ZERO (0) dBm and at a frequency of 1 090 MHz,
the receiver shall return to within 3 dB of the
specified sensitivity level  within 12 microseconds.

b) For the standard UAT receiver the following additional
requirements shall apply:

1) The receiver shall be capable of achieving 90 per
cent SMR of long UAT ADS-B messages when the
desired signal level is between –87 dBm and –10
dBm when subjected to DME interference under
the following conditions: DME pulse pairs at a
nominal rate of 3 600 pulse pairs per second at a
12 microseconds pulse spacing at a level of –56
dBm and a frequency of 979 MHz.

2) The receiver shall be capable of achieving 90 per
cent SMR of long UAT ADS-B messages when the
desired signal level is between –87 dBm and –10
dBm when subjected to DME interference under

the following conditions: DME pulse pairs at a
nominal rate of 3 600 pulse pairs per second at a
12 microseconds pulse spacing at a level of –70
dBm and a frequency of 978 MHz.

c) For the high-performance receiver the following
additional requirements shall apply:

1) The receiver shall be capable of achieving 90 per
cent SMR of long UAT ADS-B messages when the
desired signal level is between –87 dBm and –10
dBm when subjected to DME interference under
the following conditions: DME pulse pairs at a
nominal rate of 3 600 pulse pairs per second at a
12 microseconds pulse spacing at a level of –43
dBm and a frequency of 979 MHz.

2) The receiver shall be capable of achieving 90 per
cent SMR of long UAT ADS-B messages when the
desired signal level is between –87 dBm and –10
dBm when subjected to DME interference under
the following conditions: DME pulse pairs at a
nominal rate of 3 600 pulse pairs per second at a
12 microseconds pulse spacing at a level of –79
dBm and a frequency of 978 MHz.

(4) PHYSICAL LAYER CHARACTERISTICS

Regulation 48

(1) Modulation Rate

The modulation rate shall be 1.041 667 Mbps with a tolerance for aircraft transmitters of
±20 ppm and a tolerance for ground transmitters of ±2 ppm.

Note.— The tolerance on the modulation rate is consistent with the requirement on
modulation distortion (see Paragraph (3)).

(2) Modulation type

a) Data shall be modulated onto the carrier using binary continuous phase frequency
shift keying. The modulation index, h, shall be no less than 0.6;

b) A binary ONE (1) shall be indicated by a shift up in frequency from the nominal
carrier frequency and a binary ZERO (0) by a shift down from the nominal carrier
frequency.

Notes.—

1. Filtering of the transmitted signal (at base band and/or after frequency modulation)
will be required to meet the spectral containment requirement of Sub-paragraph
(1)(c)(iii). This filtering may cause the deviation to exceed these values at points
other than the optimum sampling points.

2. Because of the filtering of the transmitted signal, the received frequency offset varies
continuously between the nominal values of ±312.5 kHz (and beyond), and the
optimal sampling point may not be easily identified. This point can be defined in
terms of the so-called “eye diagram” of the received signal. The ideal eye diagram
is a superposition of samples of the (undistorted) post detection waveform shifted
by multiples of the bit period (0.96 microseconds). The optimum sampling point is
the point during the bit period at which the opening of the eye diagram (i.e. the
minimum separation between positive and negative frequency offsets at very high
signal-to-noise ratios) is maximized. An example “eye diagram” can be seen in
Figure 15-3. The timing of the points where the lines converge defines the “optimum
sampling point”. Figure 15-4 shows an eye pattern that has been partially closed by
modulation distortion.

(3) Modulation distortion

a) For aircraft transmitters, the minimum vertical opening of the eye diagram of the

transmitted signal (measured at the optimum sampling points) shall be no less than
560 kHz when measured over an entire long UAT ADS-B message containing
pseudorandom message data blocks.

b) For ground transmitters, the minimum vertical opening of the eye diagram of the
transmitted signal (measured at the optimum sampling points) shall be no less than
560 kHz when measured over an entire UAT ground uplink message containing
pseudorandom message data blocks.

c) For aircraft transmitters, the minimum horizontal opening of the eye diagram of the
transmitted signal (measured at 978 MHz) shall be no less than 0.624 microseconds
(0.65 symbol periods) when measured over an entire long UAT ADS-B message
containing pseudorandom message data blocks.

d) For ground transmitters, the minimum horizontal opening of the eye diagram of the
transmitted signal (measured at 978 MHz) shall be no less than 0.624 microseconds
(0.65 symbol periods) when measured over an entire UAT ground uplink message
containing pseudorandom message data blocks.

Notes.—

1. Schedule 15, (4)(4) defines the UAT ADS-B message types.

2. The ideal eye diagram is a superposition of samples of the (undistorted) post
detection waveform shifted by multiples of the bit period (0.96 microseconds).

(4) Broadcast message characteristics

The UAT system shall support two different message types: the UAT ADS-B message and
the UAT ground uplink message.

(a) UAT ADS-B MESSAGE

The Active portion (see Sub-paragraph (1)(f)) of a UAT ADS-B message shall contain
the following elements, in the following order:

— Bit synchronization
— Message data block
— FEC parity.

(i) BIT SYNCHRONIZATION

The first element of the Active portion of the UAT ADS-B message shall
be a 36-bit synchronization sequence. For the UAT ADS-B messages the
sequence shall be:

111010101100110111011010010011100010

with the left-most bit transmitted first.

(ii) THE MESSAGE DATA BLOCK

The second element of the Active portion of the UAT ADS-B message
shall be the message data block. There shall be two lengths of UAT ADS-
B message data blocks supported. The basic UAT ADS-B message shall
have a 144-bit message data block and the long UAT ADS-B message shall
have a 272-bit message data block.

Note.— The format, encoding and transmission order of the message data block
element is provided in Section 2.1 of Part I of the Manual on the Universal Access
Transceiver (UAT) (Doc 9861).

(iii) FEC PARITY

The third and final element of the Active portion of the UAT ADS-B
message shall be the FEC parity.

(aa) Code type
The FEC parity generation shall be based on a systematic Reed-
Solomon (RS) 256-ary code with 8-bit code word symbols.
FEC parity generation shall be per the following code:

a) Basic UAT ADS-B message: Parity shall be a RS (30, 18)
code.

Note.— This results in 12 bytes (code symbols) of parity capable of correcting up to 6
symbol errors per block.

b) Long UAT ADS-B message: Parity shall be a RS (48, 34)
code.

Note.— This results in 14 bytes (code symbols) of parity capable of correcting up to 7
symbol errors per block.

For either message length the primitive polynomial of the code
shall be as follows:

p(x) = x8 + x7 + x2 + x + 1

The generator polynomial shall be as follows:

where:

P = 131 for RS (30, 18) code,

P = 133 for RS (48, 34) code, and

α is a primitive element of a Galois field of size 256 (i.e. GF(256)).

(bb) Transmission order of FEC parity

FEC parity bytes shall be ordered most significant to least
significant in terms of the polynomial coefficients they
represent. The ordering of bits within each byte shall be most
significant to least significant. FEC parity bytes shall follow the
message data block.

(b) UAT GROUND UPLINK MESSAGE

The Active portion of a UAT ground uplink message shall contain the following
elements, in the following order:

— Bit synchronization
— Interleaved message data block and FEC parity.

(i) BIT SYNCHRONIZATION

The first element of the Active portion of the UAT ground uplink message
shall be a 36-bit synchronization sequence. For the UAT ground uplink
message the sequence shall be:

000101010011001000100101101100011101

with the left-most bit transmitted first.

(ii) INTERLEAVED MESSAGE DATA BLOCK AND FEC PARITY

(aa) Message data block (before interleaving and after de-interleaving)

The UAT ground uplink message shall have 3 456 bits of
message data block. These bits are divided into 6 groups of 576
bits. FEC is applied to each group as described in (4)(b)(ii)(bb).

Note.— Further details on the format, encoding and transmission order of the UAT
ground uplink message data block are provided in Section 2.2 of Part I of the Manual on the
Universal Access Transceiver (UAT) (Doc 9861).

(bb) FEC parity (before interleaving and after de-interleaving)

(A) Code type

The FEC parity generation shall be based on a
systematic RS 256-ary code with 8-bit code word
symbols. FEC parity generation for each of the six
blocks shall be a RS (92,72) code.

Notes.—

1. Section (4)(b)(ii)(cc) provides details on the interleaving procedure.

2. This results in 20 bytes (symbols) of parity capable of correcting up to 10 symbol
errors per block. The additional use of interleaving for the UAT ground uplink
message allows additional robustness against burst errors.

The primitive polynomial of the code is as follows:

p(x) = x8 + x7 + x2 + x + 1
The generator polynomial is as follows:

where:

P = 139, and

α is a primitive element of a Galois field of size 256 (i.e.
GF(256)).

(B) Transmission order of FEC parity

FEC parity bytes are ordered most significant to least
significant in terms of the polynomial coefficients they
represent. The ordering of bits within each byte shall be
most significant to least significant. FEC parity bytes
shall follow the message data block.

(cc) Interleaving procedure

UAT ground uplink messages shall be interleaved and transmitted
by the ground station, as listed below:

a) Interleaving procedure: The interleaved message data
block and FEC parity consists of 6 interleaved Reed-
Solomon blocks. The interleaver is represented by a 6×92
matrix, where each entry is a RS 8-bit symbol. Each row
comprises a single RS (92,72) block as shown in Table 12-
5. In this table, block numbers prior to interleaving are
represented as “A” through “F”. The information is ordered
for transmission column by column, starting at the upper
left corner of the matrix.

b) Transmission order: The bytes are then transmitted in the
following order:
1,73,145,217,289,361,2,74,146,218,290,362,3,. .

.,C/20,D/20,E/20,F/20.
Note.— On reception these bytes need to be de-interleaved so that the RS
blocks can be reassembled prior to error correction decoding.

(5) Broadcast message characteristics

The UAT system shall support two different message types: the UAT ADS-B message and
the UAT ground uplink message.

(c) UAT ADS-B MESSAGE

The Active portion (see Sub-paragraph (1)(f)) of a UAT ADS-B message shall contain
the following elements, in the following order:

— Bit synchronization
— Message data block
— FEC parity.

(i) BIT SYNCHRONIZATION

The first element of the Active portion of the UAT ADS-B message shall
be a 36-bit synchronization sequence. For the UAT ADS-B messages the
sequence shall be:

111010101100110111011010010011100010

with the left-most bit transmitted first.

(ii) THE MESSAGE DATA BLOCK

The second element of the Active portion of the UAT ADS-B message
shall be the message data block. There shall be two lengths of UAT ADS-
B message data blocks supported. The basic UAT ADS-B message shall
have a 144-bit message data block and the long UAT ADS-B message shall
have a 272-bit message data block.

Note.— The format, encoding and transmission order of the message data block
element is provided in Section 2.1 of Part I of the Manual on the Universal Access
Transceiver (UAT) (Doc 9861).

(iii) FEC PARITY

The third and final element of the Active portion of the UAT ADS-B
message shall be the FEC parity.

(aa) Code type
The FEC parity generation shall be based on a systematic Reed-
Solomon (RS) 256-ary code with 8-bit code word symbols.
FEC parity generation shall be per the following code:

c) Basic UAT ADS-B message: Parity shall be a RS (30, 18)
code.

Note.— This results in 12 bytes (code symbols) of parity capable of correcting up to 6
symbol errors per block.

d) Long UAT ADS-B message: Parity shall be a RS (48, 34)
code.

Note.— This results in 14 bytes (code symbols) of parity capable of correcting up to 7
symbol errors per block.

For either message length the primitive polynomial of the code
shall be as follows:

p(x) = x8 + x7 + x2 + x + 1

The generator polynomial shall be as follows:

where:

P = 131 for RS (30, 18) code,

P = 133 for RS (48, 34) code, and

α is a primitive element of a Galois field of size 256 (i.e. GF(256)).

(bb) Transmission order of FEC parity

FEC parity bytes shall be ordered most significant to least
significant in terms of the polynomial coefficients they
represent. The ordering of bits within each byte shall be most
significant to least significant. FEC parity bytes shall follow the
message data block.

(d) UAT GROUND UPLINK MESSAGE

The Active portion of a UAT ground uplink message shall contain the following
elements, in the following order:

— Bit synchronization
— Interleaved message data block and FEC parity.

(i) BIT SYNCHRONIZATION

The first element of the Active portion of the UAT ground uplink message
shall be a 36-bit synchronization sequence. For the UAT ground uplink
message the sequence shall be:

000101010011001000100101101100011101

with the left-most bit transmitted first.

(ii) INTERLEAVED MESSAGE DATA BLOCK AND FEC PARITY

(aa) Message data block (before interleaving and after de-interleaving)

The UAT ground uplink message shall have 3 456 bits of
message data block. These bits are divided into 6 groups of 576
bits. FEC is applied to each group as described in (4)(b)(ii)(bb).

Note.— Further details on the format, encoding and transmission order of the UAT
ground uplink message data block are provided in Section 2.2 of Part I of the Manual on the
Universal Access Transceiver (UAT) (Doc 9861).

(bb) FEC parity (before interleaving and after de-interleaving)

(B) Code type

The FEC parity generation shall be based on a
systematic RS 256-ary code with 8-bit code word
symbols. FEC parity generation for each of the six
blocks shall be a RS (92,72) code.

Notes.—

3. Section (4)(b)(ii)(cc) provides details on the interleaving procedure.

4. This results in 20 bytes (symbols) of parity capable of correcting up to 10 symbol
errors per block. The additional use of interleaving for the UAT ground uplink
message allows additional robustness against burst errors.

The primitive polynomial of the code is as follows:

p(x) = x8 + x7 + x2 + x + 1
The generator polynomial is as follows:

where:

P = 139, and

α is a primitive element of a Galois field of size 256 (i.e.
GF(256)).

(B) Transmission order of FEC parity

FEC parity bytes are ordered most significant to least
significant in terms of the polynomial coefficients they
represent. The ordering of bits within each byte shall be
most significant to least significant. FEC parity bytes
shall follow the message data block.

(cc) Interleaving procedure

UAT ground uplink messages shall be interleaved and transmitted
by the ground station, as listed below:

c) Interleaving procedure: The interleaved message data
block and FEC parity consists of 6 interleaved Reed-
Solomon blocks. The interleaver is represented by a 6×92
matrix, where each entry is a RS 8-bit symbol. Each row
comprises a single RS (92,72) block as shown in Table 12-
5. In this table, block numbers prior to interleaving are
represented as “A” through “F”. The information is ordered
for transmission column by column, starting at the upper
left corner of the matrix.

d) Transmission order: The bytes are then transmitted in the
following order:
1,73,145,217,289,361,2,74,146,218,290,362,3,. .
.,C/20,D/20,E/20,F/20.
Note.— On reception these bytes need to be de-interleaved so that the RS
blocks can be reassembled prior to error correction decoding.

(6) FIGURES FOR PART XI

Figure 15-1.  UAT Transmit Spectrum

Notes.—

1.  99 per cent of the power of the UAT spectrum is contained in 1.3 MHz (±0.65
MHz). This is roughly equivalent to the 20 dB bandwidth.

3. Spurious emissions requirements begin at ±250 per cent of the
1.3 MHz value, therefore the transmit mask requirement extends
to ±3.25 MHz.

Figure 15-2.  Time/amplitude profile of UAT message transmission

Well defined
optimum
sampling point.

Poorly defined
optimum
sampling point.
Figure 15-3.  Ideal eye diagram

Figure 15-4.  Distorted eye diagram

Poorly defined
optimum
sampling point.

SCHEDULE 16:

Regulation 52

(1) SINGLE SIDEBAND (SSB) HF COMMUNICATION SYSTEM CHARACTERISTICS
FOR USE IN THE AERONAUTICAL MOBILE SERVICE
(1) The characteristics of the air-ground HF SSB system, where used in the Aeronautical
Mobile Service, shall be in conformity with the following specifications.
(a) FREQUENCY RANGE
(i) HF SSB installations shall be capable of operation at any SSB carrier
(reference) frequency available to the Aeronautical Mobile (R) Service in
the band 2.8 MHz to 22 MHz and necessary to meet the approved
assignment plan for the region(s) in which the system is intended to operate,
and in compliance with the relevant provisions of the Radio Regulations.
Note 1.— See Introduction to Annex 10 Volume V, Chapter 3, and Figures 2-1 and 2-2*.
Note 2.— The ITU World Administrative Radio Conference, Aeronautical Mobile (R)
Service, Geneva, 1978, established a new Allotment Plan (Appendix 27, Aer to the Radio
Regulations) based on single sideband replacing the earlier double sideband Allotment Plan.
The World Radiocommunication Conference 1995 redesignated it as Appendix S.27. Minor
editorial changes were made at the World Radiocommunication Conference 1997.
(ii) The equipment shall be capable of operating on integral multiples of 1 kHz.

(b) SIDEBAND SELECTION

(i) The sideband transmitted shall be that on the higher frequency side of its
carrier (reference) frequency.
(c) CARRIER (REFERENCE) FREQUENCY

(i) Channel utilization shall be in conformity with the table of carrier
(reference) frequencies at 27/16 and the Allotment Plan at 27/186 to
27/207 inclusive (or frequencies established on the basis of 27/21, as may
be appropriate) of Appendix S27.
Note.— It is intended that only the carrier (reference) frequency be promulgated in
Regional Plans and Aeronautical Publications.
(d) CLASSES OF EMISSION AND CARRIER SUPPRESSION

(i) The system shall utilize the suppressed carrier class of emission J3E (also
J7B and J9B as applicable). When SELCAL is employed as specified in
Chapter 3 of Part II, the installation shall utilize class H2B emission.

(ii) By 1 February 1982 aeronautical stations and aircraft stations shall have
introduced the appropriate class(es) of emission prescribed in Sub-
paragraph (1)(d)(i). Effective this date the use of class A3E emission shall
be discontinued except as provided in Sub-paragraph (1)(d)(iv).

(iii) Until 1 February 1982 aeronautical stations and aircraft stations equipped
for single sideband operations shall also be equipped to transmit class H3E
emission where required to be compatible with reception by double
sideband equipment. Effective this date the use of class H3E emission shall
be discontinued except as provided in Sub-paragraph (1)(d)(iv).
(iv) For stations directly involved in coordinated search and rescue operations
using the frequencies 3 023 kHz and 5 680 kHz, the class of emission J3E
should be used; however, since maritime mobile and land mobile services
may be involved, A3E and H3E classes of emission may be used.
(v) After 1 April 1981 no new DSB equipment shall be installed.

(vi) Aircraft station transmitters shall be capable of at least 26 dB carrier
suppression with respect to peak envelope power (Pp) for classes of
emission J3E, J7B or J9B.
(vii) Aeronautical station transmitters shall be capable of 40 dB carrier
suppression with respect to peak envelope power (Pp) for classes of
emission J3E, J7B or J9B.

(e) AUDIO FREQUENCY BANDWIDTH

(i) For radiotelephone emissions the audio frequencies shall be limited to
between 300 and 2 700 Hz and the occupied bandwidth of other authorized
emissions shall not exceed the upper limit of J3E emissions. In specifying
these limits, however, no restriction in their extension shall be implied in so
far as emissions other than J3E are concerned, provided that the limits of
unwanted emissions are met (see Sub-paragraph (1)(g)).

Note.— For aircraft and aeronautical station transmitter types first installed before 1
February 1983 the audio frequencies will be limited to 3 000 Hz.

(ii) For other authorized classes of emission the modulation frequencies shall be
such that the required spectrum limits of Sub-paragraph (1)(g) will be met.
(f) FREQUENCY TOLERANCE

(i) The basic frequency stability of the transmitting function for classes of
emission J3E, J7B or J9B shall be such that the difference between the actual
carrier of the transmission and the carrier (reference) frequency shall not
exceed:

— 20 Hz for airborne installations;

— 10 Hz for ground installations.

(ii) The basic frequency stability of the receiving function shall be such that, with
the transmitting function stabilities specified in (1)(f)(i), the overall
frequency difference between ground and airborne functions achieved in
service and including Doppler shift, does not exceed 45 Hz. However, a
greater frequency difference shall be permitted in the case of supersonic
aircraft.

(g) SPECTRUM LIMITS
(i) For aircraft station transmitter types and for aeronautical station transmitters
first installed before 1 February 1983 and using single sideband classes of
emission H2B, H3E, J3E, J7B or J9B the mean power of any emission on any
discrete frequency shall be less than the mean power (Pm) of the transmitter in
accordance with the following:
— on any frequency removed by 2 kHz or more up to 6 kHz from the
assigned frequency: at least 25 dB;

— on any frequency removed by 6 kHz or more up to 10 kHz from the
assigned frequency: at least 35 dB;

— on any frequency removed from the assigned frequency by 10 kHz
or more:

a) aircraft station transmitters: 40 dB;

b) aeronautical station transmitters:

[43 + 10 log10Pm (W)] dB
(ii) For aircraft station transmitters first installed after 1 February 1983 and for
aeronautical station transmitters in use as of 1 February 1983 and using single
sideband classes of emission H2B, H3E, J3E, J7B or J9B, the peak envelope
power (Pp) of any emission on any discrete frequency shall be less than the
peak envelope power (Pp) of the transmitter in accordance with the
following:

— on any frequency removed by 1.5 kHz or more up to 4.5 kHz from
the assigned frequency: at least 30 dB;

— on any frequency removed by 4.5 kHz or more up to 7.5 kHz from
the assigned frequency: at least 38 dB;

— on any frequency removed from the assigned frequency by 7.5 kHz
or more:

a) aircraft station transmitters: 43 dB;

b) aeronautical station transmitters: for transmitter power up to
and including 50 W:

[43 + 10 log10Pp (W)] dB

For transmitter power more than 50 W: 60 dB.

Note.— See Figures 16-1 and 16-2 of Schedule 16.

(h) POWER
(i) Aeronautical station installations. Except as permitted by the relevant
provisions of Appendix S27 to the ITU Radio Regulations, the peak envelope
power (Pp) supplied to the antenna transmission line for H2B, H3E, J3E, J7B
or J9B classes of emissions shall not exceed a maximum value of 6 kW.

(ii) Aircraft station installations. The peak envelope power supplied to the
antenna transmission line for H2B, H3E, J3E, J7B or J9B classes of
emission shall not exceed 400 W except as provided for in Appendix S27
of the ITU Radio Regulations as follows:

S27/68 It is recognized that the power employed by aircraft transmitters
may, in practice, exceed the limits specified in No. 27/60.
However, the use of such increased power (which normally should
not exceed 600 W Pp) shall not cause harmful interference to
stations using frequencies in accordance with the technical
principles on which the Allotment Plan is based.

S27/60 Unless otherwise specified in Part II of this Appendix, the peak
envelope powers supplied to the antenna transmission line shall not
exceed the maximum values indicated in the table below; the
corresponding peak effective radiated powers being assumed to be
equal to two-thirds of these values:
* A3E and H3E to be used only on 3 023 kHz and 5 680 kHz.

(i) Method of operation. Single channel simplex shall be employed.

(2) TABLE FOR PART XII

Table 16-1. Priority levels for SATVOICE calls (air-to-ground/ground-to-air)

(3) FIGURES FOR PART XII

Figure 16-1. Required spectrum limits (in terms of mean power) for aircraft station
transmitter types and for aeronautical station transmitters first installed before 1 February

Figure 16-2. Required spectrum limits (in terms of peak power) for aircraft station
transmitters first installed after 1 February 1983 and aeronautical station transmitters in
use after 1 February 1983

SCHEDULE 17: SELCAL SYSTEM

Regulation 54

(1) Where a SELCAL system is installed, the following system characteristics shall be applied:

a) Transmitted code. Each transmitted code should be made up of two consecutive tone
pulses, with each pulse containing two simultaneously transmitted tones. The pulses
should be of 1.0 plus or minus 0.25 seconds duration, separated by an interval of 0.2
plus or minus 0.1 second.

b) Stability. The frequency of transmitted tones should be held to plus or minus 0.15 per
cent tolerance to ensure proper operation of the airborne decoder.

c) Distortion. The overall audio distortion present on the transmitted RF signal should not
exceed 15 per cent.

d) Per cent modulation. The RF signal transmitted by the ground radio station should
contain, within 3 dB, equal amounts of the two modulating tones. The combination
of tones should result in a modulation envelope having a nominal modulation
percentage as high as possible and in no case less than 60 per cent.

e) Transmitted tones. Tone codes should be made up of various combinations of
the tones listed in the following table and designated by colour and letter as
indicated:

Designation
Frequency (Hz)
Red A
312.6
Red B
346.7
Red C
384.6
Red D
426.6
Red E
473.2
Red F
524.8
Red G
582.1
Red H
645.7
Red J
716.1
Red K
794.3
Red L
881.0
Red M
977.2
Red P
1 083.9

Red Q
1 202.3
Red R
1 333.5
Red S
1 479.1
Note 1.— It should be noted that the tones are spaced by Log–1 0.045 to avoid the possibility of
harmonic combinations.

Note 2.— In accordance with the application principles developed by the Sixth Session of the
Communications Division, the only codes at present used internationally are selected from the red
group.

Note 3.— Guidance material on the use of SELCAL systems is contained in the Attachment to Part
II.

Note 4.— The tones Red P, Red Q, Red R, and Red S are applicable after 1 September 1985, in
accordance with Paragraph (2) of this Schedule.

(2) As from 1 September 1985, aeronautical stations which are required to communicate with
SELCAL-equipped aircraft shall have SELCAL encoders in accordance with the red
group in the table of tone frequencies of Paragraph (1) of this schedule. After 1
September 1985, SELCAL codes using the tones Red P, Red Q, Red R, and Red S may be
assigned.

SCHEDULE 18: EMERGENCY LOCATOR TRANSMITTER CODING

Regulation 58
(see Sub-regulation, 58.(2))

Note.— A detailed description of beacon coding is contained in Specification for COSPAS-
SARSAT 406 MHz Distress Beacons (C/S T.001). The following technical specifications are
specific to emergency locator transmitters used in aviation.

(1) GENERAL

(1) The emergency locator transmitter (ELT) operating on 406 MHz shall have the
capacity to transmit a programmed digital message which contains information
related to the ELT and/or the aircraft on which it is carried.

(2) The ELT shall be uniquely coded in accordance with Sub-paragraph (1)(3) and be
registered with the appropriate authority.

(3) The ELT digital message shall contain either the transmitter serial number or one
of the following information elements:

a) aircraft operating agency designator and a serial number;

b) 24-bit aircraft address;

c) aircraft nationality and registration marks.

(4) All ELTs shall be designed for operation with the COSPAS-SARSAT* system and be
type approved.

Note.— Transmission characteristics of the ELT signal can be confirmed by making use of
the COSPAS-SARSAT Type Approval Standard (C/S T.007).

(2) ELT CODING

(1) The ELT digital message shall contain information relating to the message format,
coding protocol, country code, identification data and location data, as appropriate.

(2) For ELTs with no navigation data provided, the short message format C/S T.001
shall be used, making use of bits 1 through 112. For ELTs with navigation data,
if provided, the long message format shall be used, making use of bits 1
through 144.

(3) Protected data field

(1) The protected data field consisting of bits 25 through 85 shall be protected by an
error correcting code and shall be the portion of the message which shall be unique
in every distress ELT.

(2) A message format flag indicated by bit 25 shall be set to “0” to indicate the short
message format or set to “1” to indicate the long format for ELTs capable of
providing location data.
(3) A protocol flag shall be indicated by bit 26 and shall be set to “1” for user and user
location protocols, and “0” for location protocols.

(4) A country code, which indicates the State where additional data are available on
the aircraft on which the ELT is carried, shall be contained in bits 27 through 36
which designate a three-digit decimal country code number expressed in binary
notation.

Note.— Country codes are based on the International Telecommunication Union (ITU)
country codes shown in Table 4 of Part I, Volume I of the ITU List of Call Signs and Numerical
Identities.

(5) Bits 37 through 39 (user and user location protocols) or bits 37 through 40 (location
protocols) shall designate one of the protocols where values “001” and “011” or

“0011”, “0100”, “0101”, and “1000” are used for aviation as shown in the
examples contained in this appendix.

(6) The ELT digital message shall contain either the transmitter serial number or an
identification of the aircraft or operator as shown below.

(7) In the serial user and serial user location protocol (designated by bit 26=1 and bits
37 through 39 being “011”), the serial identification data shall be encoded in binary
notation with the least significant bit on the right. Bits 40 through 42 shall indicate
type of ELT serial identification data encoded where:

-
“000” indicates ELT serial number (binary notation) is encoded in bits 44
through 63;

-
“001” indicates aircraft operator (3 letter encoded using modified
Baudot code shown in Table 5-1) and a serial number (binary
notation) are encoded in bits 44 through 61 and 62 through 73,
respectively;

-
“011” indicates the 24-bit aircraft address is encoded in bits 44 through
67 and each additional ELT number (binary notation) on the same
aircraft is encoded in bits 68 through 73.

Note.— States will ensure that each beacon, coded with the country code of the State, is
uniquely coded and registered in a database. Unique coding of serialized coded beacons can
be facilitated by including the COSPAS-SARSAT Type Approval Certificate Number which is
a unique number assigned by COSPAS-SARSAT for each approved ELT model, as part of the
ELT message.

(8) In the aviation user or user location protocol (designated by bit 26=1 and bits 37
through 39 being “001”), the aircraft nationality and registration marking shall be
encoded in bits 40 through 81, using the modified Baudot code shown in Table 18-
1 to encode seven alphanumeric characters. This data shall be right justified with
the modified Baudot “space” (“100100”) being used where no character exists.

(9) Bits 84 and 85 (user or user location protocol) or bit 112 (location protocols) shall
indicate any homing transmitter that may be integrated in the ELT.

(10) In standard and national location protocols, all identification and location data shall
be encoded in binary notation with the least significant bit right justified. The
aircraft operator designator (3 letter code) shall be encoded in 15 bits using a
modified Baudot code (Table 18-1) using only the 5 right most bits per letter and
dropping the left most bit which has a value of 1 for letters.

Table 18-1.  Modified Baudot code

Letter
Code
MSB  LSB
Figure
Code
MSB  LSB
A
111000
(-)*
011000
B
110011
C
101110
D
110010
E
110000
3
010000
F
110110
G
101011
H
100101
I
101100
J
111010
8
001100
K
111110
L
101001
M
100111
N
100110
O
100011
9
000011
P
101101
0
001101
Q
111101
1
011101
R
101010
4
001010
S
110100
T
100001
5
000001
U
111100
7
011100
V
101111
W
111001
2
011001
X
110111
/
010111
Y
110101
6
010101
Z
110001

( )**
100100
MSB
=
most significant bit
LSB
=
least significant bit
*
=
hyphen
**  =
space

EXAMPLES OF CODING

ELT serial number

Aircraft address

Aircraft operator designator and serial number

Aircraft registration marking

T = Beacon type TTT: = 000 indicates ELT serial number is encoded;
= 001 indicates operating agency and serial number are encoded;
= 011 indicates 24-bit aircraft address is encoded.

C = Certificate flag bit: 1 = to indicate that COSPAS-SARSAT Type
Approval Certificate number is encoded in bits
74 through 83 and

0 = otherwise

F = Format flag:

0  = Short Message
1  = Long Message

A = Auxiliary radio-locating device:
00 = no auxiliary radio-locating device
01 = 121.5 MHz
11 = other auxiliary radio-locating device

Note 1.— 10 bits, all 0s or National use.

Note 2.— COSPAS-SARSAT Type Approval Certificate number in binary notation with
the least significant bit on the right, or National use.

Note 3.— Serial number, in binary notation with the least significant bit on the right, of
additional ELTs carried in the same aircraft or default to 0s when only one ELT is carried.

EXAMPLE OF CODING (USER LOCATION PROTOCOL)

CC = Country Code;
E = Encoded position data source: 1 = Internal navigation device, 0 = External navigation device

EXAMPLE OF CODING (STANDARD LOCATION PROTOCOL)

CC =  Country Code;
PC =  Protocol Code 0011 indicates 24-bit aircraft address is encoded;
0101 indicates operating
agency and serial number
are encoded; 0100 indicates
ELT serial number is
encoded.
SD =  Supplementary Data bits 107 – 110 = 1101;
bit 111 = Encoded Position
Data Source (1 = internal; 0
= external) bit 112: 1 =
121.5 MHz auxiliary radio
locating device;
0 = other or no auxiliary radio locating device.

Note 1.— Further details on protocol coding can be found in Specification for
COSPAS-SARSAT 406 MHz Distress Beacon (C/S T.001).

Note 2. — All identification and location data are to be encoded in binary notation with
the least significant bit on the right except for the aircraft operator designator (3 letter
code).

Note 3. — For details on BCH error correcting code see Specification for COSPAS-SARSAT
406 MHz Distress Beacon (C/S T.001).

EXAMPLE OF CODING (NATIONAL LOCATION PROTOCOL)

CC =
ID  =
Country Code;
Identification Data =
8-bit identification data consisting of a serial number assigned by the appropri
national authority
SD =
Supplementary Data = bits 107 – 109 = 110;
bit 110 = Additional Data Flag describing the use of bits 113 to 132:
1 = Delta position; 0 = National assignment;
bit 111 = Encoded Position Data Source: 1 = internal, 0 = external;
bit 112:
1 = 121.5 MHz auxiliary radio locating device;
0 = other or no device
NU =
National use = 6 bits reserved for national use (additional
beacon type identification or other uses).

Note 1.— Further details on protocol coding can be found in Specification for
COSPAS-SARSAT 406 MHz Distress Beacon (C/S T.001).

Note 2.— All identification and location data are to be encoded in binary notation with the
least significant bit on the right.

Note 3.— For details on BCH error correcting code see Specification for COSPAS-SARSAT
406 MHZ Distress Beacon (C/S T.001).

SCHEDULE 19: GUIDANCE MATERIAL FOR THE VHF DIGITAL LINK (VDL) AND
CUMMUNICATIONS SYSTEMS

Regulation 50

(1) GUIDANCE MATERIAL FOR THE VHF DIGITAL LINK (VDL)

The Standards can be found in Part V of these Regulations.

(2) SYSTEM DESCRIPTION

(1) The VDL system provides an air-ground data communications link within the
aeronautical telecommunications network (ATN). The VDL will operate in parallel
with the other ATN air-ground subnetworks.

(2) VDL ground stations consist of a VHF radio and a computer capable of handling the
VDL protocol throughout the coverage area. The VDL stations offer connectivity via a
ground-based telecommunications network (e.g. X.25 based) to ATN intermediate
systems which will provide access to ground-based ATN end systems.

(3) In order to communicate with the VDL ground stations, aircraft are required to be
equipped with VDL avionics which will include a VHF radio and a computer capable
of handling the VDL protocol. The air-ground communication will utilize 25 kHz
channels in the VHF aeronautical mobile (route) service band.

(3) VDL PRINCIPLES

(1) Communications transfer principles

(a) Connectivity between applications running in ATN end systems (ES) using
the ATN and its subnetworks, including the VDL, for air-ground
communication is provided by the transport layer entities in these end systems.
Transport connections between airborne and ground end systems shall be

maintained through controlled changes of the precise ATN intermediate
systems (IS) and VDL network elements that provide this connectivity.

(b) Transport connections between ATN ES are not linked to a particular
subnetwork and ISO 8473 network protocol data units transmitted by an ES
can pass via any air-ground ATN compatible subnetwork (such as aeronautical
mobile- satellite service (AMSS) data link, SSR Mode S data link or VDL)
that meets the quality of service (QOS) requirements. A transport connection
between an aircraft ES and a ground ES shall be maintained as long as there
is at least one air-ground subnetwork connection between the aircraft IS and a
ground IS which has connectivity to the ground ES. In order to maximize
subnetwork connectivity, aircraft are expected to maintain air-ground
subnetwork connections via any subnetwork (AMSS, Mode S or VDL) with
which link layer connectivity can be established.

(c) The VDL subnetwork provides connectivity in the form of switched virtual
circuits between ISO 8208 data terminal equipment (DTE) entities of aircraft
and ground-based ATN intermediate systems. Due to the fact that VHF signals
have only line-of-sight propagation, it is necessary for aircraft in flight to
regularly establish link connections with new VDL ground stations in order to
maintain VHF coverage. An established VDL virtual circuit between an
aircraft DTE and a ground DTE is maintained through a controlled change to
a ground station through which the ground DTE can be accessed.

(d) VDL virtual circuits may be cleared when the aircraft or ground IS identifies a
policy situation where the virtual circuit to the ground DTE is no longer
necessary but this shall only happen if another VDL virtual circuit remains
established. A policy situation is a situation where considerations other than
coverage influence the decision to establish a connection. This could be, for
example, a situation where an aircraft is within the designated operational
coverage area of ground stations operated by different operators and a decision
must be made with which operator to establish a connection. The case where
an aircraft crosses a border between two States needs special attention. An
aircraft has to establish a virtual circuit to the DTE in the IS of the State entered
before clearing the virtual circuit with the DTE in the IS of the State left.

(e) The scenarios for subnetwork connection maintenance are shown in Figure
19-1. If the ground stations on each side of a State border do not offer ISO
8208 connectivity to the DTEs of the IS in both States, aircraft crossing the
border will have to set up a link connection to a ground station in the State

entered before being able to establish a virtual circuit to the IS of that State.
Only after establishment of the new link connection and virtual circuit, the
aircraft will clear the virtual circuit with the DTE of the IS of the country left
over the link which gave access to that IS. If the VDL aeronautical stations on
both sides of the State border offer connectivity to the IS in both States, the
changeover of the virtual circuits has to take place over the same link
connection.

(2) VDL quality of service for ATN routing

(a) The use of the VDL system for air-ground communications will depend on
the routing decisions of aircraft and ground-based ATN IS. These ISs will
decide on the path to be used for air-ground communications based on quality
of service values requested by transmitting ESs.

(b) The IS at each end of the air-ground connections must interpret the requested
QOS value and decide which of the available connections can best be met. It
is important that the level of QOS which a VDL connection is perceived as
providing is set at a level which corresponds to its true performance.

(c) In cases where the VDL is the only data link with which an aircraft has been
equipped, all communications must be routed via a VDL connection and the
value set for QOS to be provided by the connection must not block the
communication.

(d) In other cases where aircraft are equipped with other air-ground data links
(such as AMSS and SSR Mode S) there may be simultaneous parallel
connections over multiple subnetworks. In these cases, the values for QOS
provided by each subnetwork must be set so as to ensure that the VDL
connection will be used where appropriate.

(e) It is necessary that coordination take place between aircraft operators, ground
station operators and ground system operators to ensure that the right balance
is achieved between different subnetworks.

(4) VDL GROUND STATION NETWORK CONCEPT

(1) Access

(a) A VDL ground station will provide access for aircraft to the ground ATN IS
using the VDL protocol over a VHF channel.

(2) Institutional issues concerning VDL ground station network operators

(a) An ATS provider wishing to use VDL for air traffic service (ATS)
communications needs to ensure that the VDL service is available. The ATS
provider can either operate the VDL ground station network itself or arrange
for the operation of the VDL stations (or VDL network) by a
telecommunications service provider. It seems likely that individual States
will make different arrangements for the provision of VDL service to
aircraft. Operation and implementation of VDL need to be coordinated at a
regional level in order to ensure acceptable service on international routes.

(b) The use of a VDL ground station network by entities external to the ATS
provider will be subject to service agreements between the ATS provider
and the telecommunications service provider. These agreements set out the
obligations of the two parties and need, in particular, to be specific on the
quality of service provided as well as the characteristics of the user interface.

(c) It seems likely that some VDL ground station network operators will levy
user charges. These are expected to be levied either on the aircraft operators
and/or on the ATS providers. It is necessary to ensure that the use of VDL
is feasible for those aircraft operators intended to use VDL for ATS/AOC
communications.

(3) VDL ground station equipment

(a) A VDL ground station will consist of a VHF radio and a computer which
may be separate or integrated with the radio. The VDL functionality of the
VHF radio equipment will be similar to that installed in aircraft.

(b) The provision of network status monitoring is an important element in the

maintenance of the highest availability possible.

(4) Ground station siting

(a) The line of sight limitations of VHF propagation is an important factor in
the siting of ground stations. It is necessary to ensure that the ground stations
are installed in a manner which provides coverage throughout the designated
operational coverage area (DOC).

(b) The coverage requirements for VDL depend on the applications that are
intended to operate over the VDL. These applications may function, for
example, when an aircraft is at en-route altitude, in a terminal area or on the
ground at an airport.

(c) En-route coverage can be provided using a small number of ground stations
with a large DOC (for example, the range of a VHF signal from a station at
sea level and an aircraft at 37 000 ft is approximately 200 NM). Hence, it is
in fact desirable that the smallest number of ground stations possible be used
to provide en-route coverage in order to minimize the possibility of
simultaneous uplink transmissions from ground stations which may cause
message collisions on the VHF channel. The factors limiting en-route
coverage will be availability of landmass and the availability of a
communications link from a ground station to other ground systems.

(d) Terminal area coverage requires, in general, the installation of ground
stations at all airports where VDL operation is required in order to ensure
coverage throughout the terminal area.

(e) Aerodrome surface communication coverage must be provided by a ground
station at the airport but, due to the physical structure of the airport, it may
not be possible to guarantee coverage in all areas with a single station.

(5) Ground station frequency engineering

(a) The choice of the VHF channel on which a ground station will operate
depends on the coverage that the ground station will be required to provide.

Coverage on a particular channel is provided by a collection of ground
stations operating on that channel and the communications on that channel
will occupy the channel for all the ground stations in a coverage area.

(b) As with VHF voice communications, VDL communications cannot be
limited to propagating only within States, and frequency coordination
between States will be required in the allocation of VDL frequencies. The
nature of the protocol does, however, allow for frequency re-use by several
ground stations within the same coverage area and hence the rules for the
assignment of frequencies are not the same as for voice communications.

(c) The carrier sense multiple access (CSMA) media access control protocol
(MAC) layer used in VDL cannot exclude message collisions if some
stations using a frequency channel cannot receive the transmissions of other
stations, a situation known as a hidden transmitter situation. Hidden
transmitters lead to simultaneous transmissions which can cause the
intended receiver of one or both transmissions to be unable to decode the
received signal.

(d) A frequency will be assigned to providing en-route coverage and all the en-
route stations will be set to operate on this frequency. In order to minimize
the probability of simultaneous transmissions on the channel by hidden
transmitters in a CSMA environment, this channel may not be used for
terminal area or aerodrome surface communications except in areas of very
low channel loading.

(e) The VDL SARPs call for the provision of a common signalling channel
(CSC) on which access to VDL service will be guaranteed in all areas where
VDL Mode 2 service is available. This is especially important at airports
and on the edge of VDL en-route coverage zones where aircraft are likely
to establish initial VDL connectivity. Since the characteristics of Mode 1
and Mode 2 radio frequency transmissions are not compatible, the CSC
cannot be used for Mode 1 communications. There is no requirement for a
CSC for VDL Mode 1.

(6) Ground station connection to intermediate systems

(a) In order to provide access to the ground systems which are connected to
the aeronautical telecommunications network, a VDL ground station

needs to be connected to one or more ATN IS. The purpose of a VDL
ground station is to interconnect aircraft with the ground-based ATN via
which communications with terrestrial ATN ES can take place.

(b) The ground-based ATN IS can be co-hosted in the VDL ground station
computer in which case the VDL subnetwork virtual circuit will end in
that computer. This architecture will have an impact on the exchanges
required when an aircraft establishes a VDL link with a new ground
station. The exact exchange will depend on whether the ground stations
contain separate IS or elements of the same distributed intermediate
system.

(c) If the IS is not contained in the VDL ground station, it will be connected
to the ground station by one of the following means:

a) wide area network (WAN);

b) local area network (LAN); and

c) dedicated communications line.

(d) In all cases, in order to be in accordance with the Manual of the
Aeronautical Telecommunication Network (ATN) (Doc 9578) for
providing an open systems interconnection (OSI) compatible connection-
oriented subnetwork service between the aircraft IS and the ground-based
IS, the VDL ground station computer will be required to extend the VDL
virtual circuit across the terrestrial network or link.

(e) In order to provide simultaneous virtual circuits to several terrestrial ISs,
the VDL ground station computer needs to contain a VDL subnetwork
entity capable of converting addresses in VDL subnetwork call requests
into addresses in the ground-based network.

(5) VDL AIRBORNE OPERATING CONCEPT

(1) Avionics

(a) VDL avionics. In order to operate in a VDL network, aircraft need to be
equipped with an avionics system providing the VDL subnetwork user
(ISO 8208 DTE) function. The system providing this function will also
provide the subnetwork user functions for the other air-ground ATN-
compatible subnetworks and the aircraft ATN intermediate system
function and, hence, its development is necessary in order to provide ATN
communications to multiple end-systems or over multiple air-ground
subnetworks.

(2) VDL avionics certification

(a) The VHF digital radio may also provide for double-side band amplitude
modulation (DSB-AM) voice capability for emergency back-up to VHF
radios used for voice communications. It would be necessary in this case
to demonstrate that the VDL functionality of the VDR does not interfere
with the DSB-AM voice functionality.

(b) The VDL function in the VHF digital radio provides an air-ground
data link service to the VDL subnetwork user entity of the aircraft ATN
intermediate system. If the provision of a VHF subnetwork service to an
ATN intermediate system were considered an essential service for a
particular installation, the VDL functionality of the VDR would need
to be certified as an essential function. The use of VDL for ATS
communications is not, however, intended to require two aircraft radios
to operate simultaneously in VDL mode.

(3) Registration of aircraft with VDL network operators

(a) For normal communications service, it is to be expected that aircraft
operators will be required to register their aircraft with the network
operators. In emergency or back-up situations, it must be possible for any
VDL-equipped aircraft to establish connectivity over any VDL ground
station network.

(b) Registration of aircraft VDL stations with VDL network operators is
desirable for network management since, for example, a network operator
may identify a temporary fault in the VDL communications from an
aircraft and would wish to contact the operator of the aircraft in order to
have the fault resolved. Registration of aircraft is also useful in planning
the required ground station network capacity. Registration with a VDL
ground station network operator does not necessarily imply that the
aircraft operator will be charged for use of the VDL ground station
network.

Figure 19-1.

(6) VHF COMMUNICATIONS

(1) Audio characteristics of VHF communication equipment

(a) The aeronautical radiotelephony services represent a special case of the
application of radiotelephony, in that the requirement is for the
transmission of messages in such a way that fidelity of wave form is of
secondary importance, emphasis being upon fidelity of basic intelligence.
This means that it is not necessary to transmit those parts of the wave form
which are solely concerned with individuality, accent and emphasis.

(b) The effective acceptance bandwidth for 8.33 kHz equipment is required to
be at least plus and minus 3 462 Hz. This value considers the general case,
i.e. air-to-ground transmissions and consists of 2 500 Hz audio
bandwidth, 685 Hz for an aircraft transmitter instability of 5 ppm, 137 Hz
for a ground receiver instability of 1 ppm and 140 Hz due to Doppler shift.

(2) Offset carrier system in 25 kHz, 50 kHz and 100 kHz spaced channels

The following are examples of offset carrier systems which meet the requirements of Sub-
regulation 50.(1)(a)(i).

a) 2-carrier system. Carriers should be spaced at plus and minus 5 kHz. This
requires a frequency stability of plus or minus 2 kHz (15.3 parts per
million at 130 MHz).

b) 3-carrier system. Carriers should be spaced at zero and plus and minus
7.3 kHz. This requires a frequency stability of plus or minus 0.65 kHz (5
parts per million at 130 MHz).

The following are examples or 4- and 5-carrier systems which meet the requirements of Sub-
regulation 50.(1)(a)(i).

c) 4-carrier system. Carriers should be spaced at plus and minus 2.5 kHz
and plus and minus 7.5 kHz. This requires a frequency stability of plus or
minus 0.5 kHz (3.8 parts per million at 130 MHz).

d) 5-carrier system. Carriers should be spaced at zero, plus and minus 4 kHz
and plus and minus 8 kHz. A frequency stability in the order of plus or
minus 40 Hz (0.3 parts per million at 130 MHz) is an achievable and
practicable interpretation of the requirement in this case.

Note 1.— The carrier frequency spacings referred to above are with respect to the assigned
channel frequency.

Note 2.— In aircraft receivers which employ a measurement of the received carrier-to-
noise ratio to operate the mute, the audio heterodynes caused by the reception of two or

more off-set carriers can be interpreted as noise and cause the audio output to be muted
even when an adequate wanted signal is present. In order that the airborne receiving
system can conform with the sensitivity recommendations contained in Sub-regulation
51.(2)(b), the design of the receivers may need to ensure that their sensitivity is maintained
at a high level when receiving off-set carrier transmissions. The use of a carrier level
override is an unsatisfactory solution to this requirement, but where it is employed, setting
the override level as low as possible can ameliorate the problem.

(3) Immunity performance of COM receiving systems in the presence of VHF FM
broadcast interference

(a) With reference to the Note of Sub-regulation 51.(3)(b), the immunity
performance defined there must be measured against an agreed measure of
derogation of the receiving system’s normal performance, and in the
presence of, and under standard conditions for the input wanted signal. This
is necessary to ensure that the checking of receiving station equipment on
bench test can be performed to a repeatable set of conditions, and results,
and to facilitate their subsequent approval. An adequate measure of
immunity performance may be obtained by the use of wanted signal of
minus 87 dBm into the receiving equipment and the signal modulated with
a 1 kHz tone at 30 per cent modulation depth. The signal-to-noise ratio
should not fall below 6 dB when the interfering signals specified at Sub-
regulations 51.(a) and (b). The broadcast signals should be selected from
frequencies in the range between 87.5 and 107.9 MHz and should be
modulated with a representative broadcast type signal.

Note 1.— The signal level of minus 87 dBm assumes a combined antenna and feeder gain of
0 dB.

Note 2.— The reduction in the signal-to-noise ratio quoted above is for the purpose of
standardization when checking that receiving station equipment on bench measurements meet
the required immunity. In the planning of frequencies and in the assessment of protection from
FM broadcast interference, a value not less than this, and in many cases higher, depending on
the operational circumstances in individual cases, should be chosen as the basis of the
interference assessment.

(7) SELCAL SYSTEM

(a) This material is intended to provide information and guidance relating to the
operation of the SELCAL system. It is associated with the Recommended Practices
contained in Schedule 17 of these regulations.

a) Function. The purpose of the SELCAL system is to permit the selective
calling of individual aircraft over radiotelephone channels linking the
ground station with the aircraft, and is intended to operate on en-route
frequencies with existing HF and VHF ground-to-air communications
transmitters and receivers with a minimum of electrical and mechanical
modification.
The
normal
functioning
of
the
ground-to-air
communications link should be unaffected, except at such time as the
selective calling function is being formed.

b) Principles of operation. Selective calling is accomplished by the coder of
the ground transmitter sending a single group of coded tone pulses to the
aircraft receiver and decoder. The airborne receiver and decoder
equipment is capable of receiving and interpreting, by means of an
indicator, the correct code and rejecting all other codes in the presence of
random noise and interference. The ground portion of the coding device
(ground selective calling unit) supplies coded information to the ground-
to-air transmitter. The airborne selective calling unit is the special
airborne equipment which operates with existing communications
receivers on the aircraft to permit decoding of the ground-to-air signals
for display on the signal indicator. The type of signal indicator can be
chosen to suit operational requirements of the user and may consist of a
lamp, a bell, a chime or any combination of such indicating devices.

Made this 26th day of February, 2024

-----------------------------------
Anthony Whittier
Director General
