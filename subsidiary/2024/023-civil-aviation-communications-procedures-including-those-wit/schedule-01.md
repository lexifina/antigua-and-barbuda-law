SCHEDULE 1
Regulations 11, 32, 33 and 34.

1.
MESSAGE FORMAT — INTERNATIONAL ALPHABET NO. 5 (IA-5)-
When it has been agreed between the administrations concerned to use International Alphabet
No. 5 (IA-5) the format described in this Schedule shall be used. All messages, other than those
prescribed in regulation 47 shall comprise the components specified in Sub-paragraphs (1) to (6)
inclusive.
Note 1.— An illustration of the IA-5 message format is given in Figure 1-1.

Note 2.— In the subsequent standards relative to message format the following symbols have
been used in making reference to the functions assigned to certain signals in IA-5.

Symbol

Signification

<

CARRIAGE RETURN (character position 0/13)
≡

LINE FEED (character position 0/10)
→

SPACE (character position 2/0).

(1) The heading shall comprise—
(a)
start-of-heading (SOH) character 0/1;
(b)
transmission identification comprising—
(i)
circuit or link identification; and
(ii)
channel-sequence number;
(c)
additional service information (if necessary) comprising:
(i)
one SPACE; and
(ii)
no more than 10 characters.
(d)
On point-to-point circuits or links, the identification shall consist of three letters
selected and assigned by the transmitting station; the first letter identifying the

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
transmitting, the second letter the receiving end of the circuit, and the third letter
the channel. Where only one channel exists, the letter A shall be assigned. Where
more than one channel between stations is provided, the channels shall be identified
as A, B, C, etc., in respective order. On multipoint channels, the identification shall
consist of three letters selected and assigned by the circuit control or master station.
(e)
Except as provided in sub-paragraph (1) (f) immediately below three-digit
channel- sequence numbers from 001 to 000 (representing 1000) shall be assigned
sequentially by telecommunication stations to all messages transmitted directly
from one station to another. A separate series of these numbers shall be assigned
for each channel and a new series shall be started daily at 0000 hours.
(f)
the expansion of the channel-sequence number to preclude duplication of the same
numbers during the 24-hour period shall be permitted subject to agreement between
the Authorities responsible for the operation of the circuit.
(g)
the transmission identification shall be sent over the circuit in the following
sequence—
(i)
transmitting-terminal letter;
(ii)
receiving-terminal letter;
(iii)
channel-identification letter;
(iv)
channel-sequence number.
(h)  Additional service information shall be permitted to be inserted following the
transmission identification subject to agreement between the Authorities
responsible for the operation of the circuit. Such additional service information
shall be preceded by a SPACE (→) followed by not more than 10 characters
inserted into the heading of message immediately following the last digit of the
channel-sequence number and shall not contain any alignment functions. When no
such additional service information is added the information in subparagraph (g)
shall be followed immediately by that of paragraph (2) immediately below.
(2) The address shall comprise:

(a) alignment function [<≡];
(b) priority indicator;
(i) the priority indicator shall consist of the appropriate two- letter group
assigned by the originator in accordance with the following:

Priority indicator
Message category
SS
distress messages
DD
urgency messages
FF
flight safety messages
GG
meteorological messages
GG
flight regularity messages
GG
aeronautical information services messages
KK
aeronautical
administrative messages, as
appropriate service messages
(ii)
The order of priority shall be the same as specified in regulation
24.

(c) addressee indicator(s).
(i) An addressee indicator, which shall be immediately preceded by a
SPACE, except when
    it is the first address indicator of the second or third line of addresses,
shall comprise:
(aa) the four-letter location indicator of the place of destination;
(bb) the three-letter designator identifying the organisation or function
(aeronautical authority, service or aircraft operating agency)
addressed;
(cc) an additional letter, which shall represent a department, division or
process within the organisation or function addressed. The letter X
shall be used to complete the address when explicit identification is
not required.
(ii) Where a message is to be addressed to an organisation that has not been
allocated an
    ICAO three-letter designator of the type prescribed in subparagraph
(3)(c)
(iii)the location indicator of the place of destination shall be followed
by the ICAO three-letter designator YYY (or the ICAO three-letter
designator YXY in the case of a military service or organisation). The
name of the addressee organisation shall then be included in the first
item in the text of the message. The eighth position letter following the
ICAO three-letter designator YYY or YXY shall be the filler letter X.

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
(iv) Where a message is to be addressed to an aircraft in flight and,
therefore, requires handling over the AFTN for part of its routing
before retransmission over the Aeronautical Mobile Service, the
location indicator of the aeronautical station which is to relay the
message to the aircraft shall be followed by the ICAO three-letter
designator ZZZ. The identification of the aircraft shall then be
included in the first item of the text of the message. The eighth
position letter following the ICAO three-letter designator ZZZ shall be
the filler letter X.
(v) The complete address shall be restricted to three lines of page-printing
copy, and, except as provided in paragraph 2, a separate addressee
indicator shall be used for each addressee whether at the same or
different locations.
(vi) The completion of the addressee indicator group(s) in the address of a
message shall be immediately followed by the alignment function.
(vii) Where messages are offered in page-copy form for transmission and
contain more addressee indicators than can be accommodated on three
lines of a page copy, such messages shall be converted, before
transmission, into two or more messages, each of which shall conform
with the provisions of subparagaph (2)(c)(vi) immediately above.
During such conversion, the addressee indicators shall, in so far as
practicable, be positioned in the sequence which will ensure that the
minimum number of retransmissions will be required at subsequent
communication centres.

Figure 1-1. Message format International Alphabet No. 5 (IA-5)

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
(3) The origin shall comprise:
 (a) filing time which shall comprise the 6-digit date-time group indicating
the date and time of filing the message for transmission;
(b) originator indicator which shall be immediately preceded by a SPACE and
comprise:
1. the four-letter location indicator of the place at which the message is
originated;
2. the three-letter designator identifying the organisation
or function
(aeronautical authority, service or aircraft operating agency) which
originated the message;
3. an additional letter to represent a department, division or process within
the organisation or function of the originator and letter X to complete the
address when explicit identification is not required;
(c) where a message is originated by an organisation that has not been allocated
an ICAO three-letter designator of the type prescribed in Sub-paragraph (3)(b)
of Schedule 1, the location indicator of the place at which the message is
originated shall be followed immediately by the ICAO three-letter designator
YYY followed by the filler letter X (or the ICAO three-letter designator YXY
followed by the filler letter X in the case of a military service or organisation).
The name of the organisation (or military service) shall then be included in the
first item in the text of the message.
(d) Messages relayed over the Aeronautical Fixed Telecommunication Network
that have been originated in other networks shall use a valid AFTN originator
indicator that has been agreed for use by the relay or gateway function linking
the AFTN with the external network.
(e) Where a message originated by an aircraft in flight requires handling on the
Aeronautical Fixed Telecommunication Network for part of its routing before
delivery, the originator indicator shall comprise the location indicator of the
aeronautical station responsible for transferring the message to the AFTN,
followed immediately by the ICAO three-letter designator ZZZ followed by
the filler letter X. The identification of the aircraft shall then be included in the
first item in the text of the message.
(f) When necessary, priority alarm shall be used only for distress messages and

consist of five successive BEL (0/7) characters;

Note.— Use of the priority alarm will actuate a bell (attention) signal at the receiving
teletypewriter station, other than at those fully automatic stations which may provide a similar
alarm on receipt of priority indicator SS, thereby alerting supervisory personnel at relay centres
and operators at tributary stations, so that immediate attention may be given to the message.

(g) optional heading information that shall be included in the origin line provided
a total of 69 characters is not exceeded and subject to agreement between the
Administrations concerned. The presence of the optional data field shall be
indicated by one occurrence of the SPACE character immediately preceding
optional data alignment function;
(h) start-of-text character, character 0/2 (STX); and
   (i)   When additional addressing information in a message needs to be
exchanged between source and destination addresses, it shall be conveyed in
the optional data field (ODF), using the following specific format:
(i) characters one and full stop (1.) to indicate the parameter code for the
additional address  function;
(ii)
three modifier characters, followed by an equal sign (=) and the
assigned 8-character ICAO address; and
(iii)
the character hyphen (-) to terminate the additional address
parameter field.
(iv)
When a separate address for service messages or inquiries is
different from the originator indicator, the modifier SVC shall be
used.
(v)
The origin line shall be concluded by an alignment function [<≡]
and the start-of-text (STX) (0/2) character.
(4) Text

(a) The text of messages shall be drafted in accordance with subparagraph (6)(h)
and shall consist of all data between STX and ETX.

(b) When an originator’s reference is used, it shall appear at the beginning of the
text, except as provided in subparagraphs (f) and (g).

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024

(c) When the ICAO three-letter designators YXY, YYY or ZZZ comprise the
second element of the addressee indicator and it, therefore, becomes necessary to
identify in the text the specific addressee of the message, such identification
group shall precede the originator’s reference (if used) and become the first item
of the text.

(d) When the ICAO three-letter designators YXY, YYY or ZZZ comprise the
second element of the originator indicator and it thus becomes necessary to
identify in the text the name of the organisation (or military service) or the
aircraft which originated the message, such identification shall be inserted in the
first item of the text of the message.
(e)
When applying the provisions of subparagraphs (f) and (g) to messages
where the ICAO three-letter designator(s) YXY, YYY, ZZZ refer to two or more
different organisations (or military services), the sequence of further identification
in the text shall correspond to the complete sequence used in the address and
originator indicator of the message. In such instance, each addressee identification
shall be followed immediately by an alignment function. The name of the (YXY,
YYY or ZZZ) organisation originating the message shall then be preceded with
“FROM”. “STOP” followed by an alignment function shall then be included in the
text at the end of this identification and preceding the remainder of text.
(f)
An alignment function shall be transmitted at the end of each printed
line of the text. When it is desired to confirm a portion of the text of a message in
teletypewriter operation, such confirmation shall be separated from the last text
group by an alignment function [<≡] and shall be indicated by the abbreviation
CFM followed by the portion being confirmed.
(g) Where messages are prepared off-line, e.g. by preparation of a paper tape,
errors in the text shall be corrected by backspacing and replacing the character in
error by character DEL (7/15).
 (h) Corrections to textual errors made in on-line operations shall be corrected by
inserting →E→E→E→ following the error, then retyping the last correct word
(or group).

(i) When it is not discovered until later in the origination process that an error
has been made in the text, the correction shall be separated from the last text
group, or confirmation, if any, by an alignment function [<≡]. This shall be
followed by the abbreviation COR and the correction.
(j) Stations shall make all indicated corrections on the page-copy prior to local

delivery or a transfer to a manually operated circuit.
 (k) When messages are transmitted only on low-speed circuits, the text of messages
entered by the AFTN origin station shall not exceed 1 800 characters in length.
AFTN messages exceeding 1 800 characters shall be entered by the AFTN origin
station in the form of separate messages
Note 1. — Low-speed circuits operate at 300 bits per second or less.

Note 2. — The character count includes all printing and non-printing characters in the text from,
but not including, the start-of-text signal to, but not including, the first alignment function of the
ending.

(i) The transmission on medium- or high-speed circuits of AFTN
messages with text exceeding 1 800 characters that have not been
entered by the AFTN origin station in the form of separate messages
shall be subject to agreement between the administrations concerned
and not diminish the performance characteristics of the network or
link.
Note 1. — Medium-speed circuits operate at speeds in the range between 300 and 3 000 bits per
second. High-speed circuits operate at speeds in excess of 3 000 bits per second.

Note 2.— The character count includes all printing and non-printing characters in the text from,
but not including,

(5) Ending

(a) The ending of a message shall comprise the following in the order stated:

(i) an alignment [<≡] function following the last line of text;
(ii)
page-feed character, character 0/11 (VT);
(iii)
end-of-text character 0/3 (ETX).
(b) Station terminal equipment (page printers) on the International Alphabet
Number 5 (IA-5) shall be provided with a capability to generate sufficient line
feed functions for local station use upon the reception of a VERTICAL TAB
character (0/11).

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
(c) When the message does not transit ITA-2 portions of the AFTN, or where
Administrations have made provisions to add automatically the second carriage
return before transmission to an ITA-2 circuit, one carriage return in the
alignment function and end-of-line function shall be permitted subject to
agreement between the administrations concerned.
(d) Messages entered by the AFTN origin station shall not exceed 2 100 characters
in length, when transmitted only on low-speed circuits.

Note 1.— Low-speed circuits operate at 300 bits per second or less.

Note 2.— The character count includes all printing and nonprinting characters in the message
from and including the start-of-heading character (SOH) to and including the end-of-text
character.

(e) The transmission on medium- or high-speed circuits of AFTN messages exceeding
2 100 characters that have not been entered by the AFTN origin station in the form
of separate messages shall be subject to agreement between the Administrations
concerned and not diminish the performance characteristics of the network or link.
Note 1.— Medium-speed circuits operate at speeds in the range between 300 and 3 000 bits per
second. High-speed circuits operate at speeds in excess of 3 000 bits per second.
Note 2.— The character count includes all printing and non-printing characters in the message
from and including the start-of-heading character (SOH) to and including the end-of-text
character.
(f) Except as provided in subparagraphs (6)(h) to (6)(k), the procedures of regulations
49 to 51 shall be used for messages using IA-5 code.
(g) The transmission of message texts that do not require conversion to the IA-2 code
and format and with message lines containing more than 69 printable and non-
printable characters shall be subject to agreement between the Administrations
concerned
(h) Channel-check transmissions- In the case where continuous control of channel
condition is not provided the following periodic transmissions shall be sent on
teletypewriter circuits:
(i)
heading line; S

(ii)
alignment function T; X
(iii)
the procedure signal CH; E
(iv)
alignment function T. X
(i) A receiving station shall check the transmission identification of the incoming
transmission specified in sub-paragraph (h) to ensure its correct sequence in
respect of all messages received over that incoming channel.
Note.— Application of this procedure provides some measure of assurance that channel
continuity is maintained; however, a continuously controlled channel is much more preferable in
that data integrity can also be improved.
(j) Where a circuit is unoccupied and uncontrolled, the transmission identified in
subparagraph (6)(h) shall be sent at H + 00, H + 20, H + 40.
(k)
The receipt of distress messages (priority indicator SS) shall be individually
acknowledged by the AFTN destination station by sending a service message to
the AFTN origin station. Such acknowledgement of receipt shall take the format of
a complete message addressed to the AFTN origin station, shall be assigned priority
indicator SS and the associated priority alarm, and shall have a text comprising:
(i)
the procedure signal R;
(ii)
the origin line without priority alarm, or optional heading information of the
message being acknowledged;
(iii)
the ending.

Note.— The following example illustrates the application of the subparagraph (6)(k) procedures:

Heading

<≡ SS → LECBZRZX <≡
121322 → EGLLYFYX (Priority Alarm) <≡
S
TR → 121319 → LECBZRZX <≡
X

Ending.

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024

2.
Action taken on mutilated messages in IA-5 detected in computerised AFTN relay
stations
(1) On channels employing continuous control the mutilation detection and subsequent recovery
shall be a function of the link control procedures and shall not require the subsequent sending
of service or CHECK TEXT NEW ENDING ADDED messages.

(2) On channels not employing continuous control the relay station shall employ the following
procedures:
(a)
If, during the reception of a message a relay station detects that the message has
been mutilated at some point ahead of the end- of-text character, it shall;
(i)
cancel the onward routing responsibility for the message; and
(ii)
send a service message to the transmitting station requesting a
retransmission.
Note.— The following example illustrates a typical text of a service message in which the
foregoing procedure has been applied in respect of a mutilated message:

SVC→QTA→RPT→ABC 123
(b)
When the provisions of subparagraph (2)(a) are applied, the station receiving
the service message shall reassume responsibility for the referenced message with
a new (correct in sequence) transmission identification. If that station is not in
possession of an unmutilated copy of the original message, it shall send a message
to the originator as identified by the originator indicator in the origin of the
mutilated message, requesting repetition of the incorrectly received message.

Note.— The following example illustrates a typical text of a service message in which the
foregoing procedure has been applied in respect of a mutilated message having as its origin
“141335 CYULACAX”:
SVC→QTA→RPT→141335→CYULACAX (ending)

(3) If, after transmission of the text material of a message, a relay station can detect that there is
no complete end-of-text character, but has no practical means of discovering whether the
irregularity has affected only the end-of-text character, or whether it has also caused part of the
original text to have been lost, it shall insert into the channel the following:
(a) <≡CHECK≡TEXT≡
NEW→ENDING→ADDED
(b) its own station identification;
(c) (ending).

3.
Transfer of AFTN messages over code and byte independent circuits and networks
(1)
When AFTN messages are transferred across code and byte
independent circuits and networks of       the AFS, the following shall apply.

(a) Except as provided in subparagraph (1)(c) the heading line of the message
shall be omitted.The message shall start with an alignment function followed by the address.

(b) The message shall end with a complete ending.

(c) For the purposes of technical supervision, entry centres shall be permitted to
insert additional data preceding the first alignment function and/or following the ending of the
message.

(d)
When the provisions of subparagraph (1)(c) above are applied, the data added shall
not include  ither carriage return or line feed characters or any of the combinations
listed in
paragraph 1 (3) of Schedule 1 to these Regulations.

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
