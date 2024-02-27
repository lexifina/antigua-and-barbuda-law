SCHEDULE 9
Regulations 56 and 58
AERONAUTICAL MOBILE SERVICE — DATA LINK
COMMUNICATIONS
1.
General
(1) While the provisions of this Schedule are based primarily on the use of controller-
pilot data link communications (CPDLC), the  provisions of paragraph 2 would apply
to other data link applications, where applicable, including Data link—flight information
services (e.g. D-ATIS, DVOLMET, etc.).

(2) Before entering an airspace where data link applications are used by the ATS unit, data
link communications shall be initiated between the aircraft and the ATS unit in order to
register the aircraft and, when necessary, allow the start of a data link application. This
shall be initiated by the aircraft, either automatically or by the pilot, or by the ATS unit
on address forwarding.

(3) The logon address associated with an ATS unit shall be published in the Aeronautical
Information Publications in accordance with Civil Aviation (Aeronautical
Telecommunications) Regulations 2023. Aircraft Initiation

(4) On receipt of a valid data link initiation request from an aircraft approaching or within a
data link service area, the ATS unit shall accept the request and, if able to correlate it
with a flight plan, shall establish a connection with the aircraft.

ATS Unit Forwarding

(5) The ground system initially contacted by the aircraft shall provide to the next ATS unit
any relevant updated aircraft information in sufficient time to permit the establishment
of data link communications.

Failure
(6) In the case of a data link initiation failure, the data link system shall provide an indication
of the failure to the appropriate ATS unit(s). The data link system shall also provide an
indication of the failure to the flight crew when a data link initiation failure results from
a logon initiated by the flight crew.

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
Note.— When the aircraft’s logon request results from responding to a contact request by a
transferring ATS unit, then both ATS units will receive the indication

(7) The ATS unit shall establish procedures to resolve, as soon as practicable, data link
initiation failures. Procedures shall include, as a minimum, verifying that the aircraft is
initiating a data link request with the appropriate ATS unit (i.e. the aircraft is
approaching or within the ATS unit’s control area); and if so:

(a) when a flight plan is available, verify that the aircraft identification,
aircraft registration, or aircraft address and other details contained in the
data link initiation request correspond with details in the flight plan, and
where differences are detected verify the correct information and then make
the necessary changes; or

(b) when a flight plan is not available, create a flight plan with sufficient
information in the flight data processing system, to achieve a successful
data link initiation; then

(c) arrange for the re-initiation of data link.

(8) The aircraft operator shall establish procedures to resolve, as soon as practicable, data
link initiation failures. Procedures shall include, as a minimum, that the pilot:

(a)
verify the correctness and consistency of the flight plan information available in the
FMS or equipment from which data link is initiated, and where differences are
detected make the necessary changes; and

(b)
verify the correct address of the ATS unit; then

(c)
re-initiate data link.
2.
Composition of data link messages
(1) The text of messages shall be composed in standard message format (e.g. CPDLC
message set), in plain language or in abbreviations and codes, as prescribed in
regulation 16. Plain language shall be avoided when the length of the text can be
reduced by using appropriate abbreviations and codes. Nonessential words and
phrases, such as expressions of politeness, shall not be used.

(2)
The following characters are allowed in the composition of messages—
Letters: ABCDEFGHIJKLMNOPQRSTUVWXYZ
(upper case only);

Figures: 1 2 3 4 5 6 7 8 9 0;

Other signs:
- (hyphen)
? (question mark)
: (colon)
( (open bracket)
) (close bracket)
. (full stop, period, or decimal point)
, (comma)
’ (apostrophe)
= (double hyphen or equal sign)
/ (oblique)
+ (plus sign)

and the space character.

Characters other than those listed above shall not be used in messages.

(3) Roman numerals shall not be employed. If the originator of a message wishes the
addressee to be informed that Roman figures are intended, the Arabic figure or figures
shall be written and preceded by the word ROMAN.
(4)
Display of data link messages
(a)
Ground and airborne systems shall allow for messages to be appropriately
displayed, printed when required, and stored in a manner that permits timely

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
and convenient retrieval should such action be necessary.
(b)
Whenever textual presentation is required, the English language shall be
displayed as a minimum.
3.
CPDLC procedures
(1)
In all communications the highest standard of discipline shall be observed at all
times.
(a)
Consequences of human performance, which could affect the accurate
reception and comprehension of messages, shall be taken into consideration
when composing a message.
Note.— Guidance material on human performance can be found in the Human Factors Training
Manual (Doc 9683) and Human Factors Guidelines for Air Traffic Management (ATM)Systems
(Doc 9758).
(2)
Ground and airborne systems shall provide controllers and pilots with the
capability to review and validate any operational messages they send.
(3)
Ground and airborne systems shall provide controllers and pilots with the capability
to review, validate and when applicable, acknowledge any operational messages
they receive.
(4)
The controller shall be provided with the capability to respond to messages,
including emergencies, to issue clearances, instructions and advisories, and to
request and provide information, as appropriate.
(5)
The pilot shall be provided with the capability to respond to messages, to request
clearances and information, to report information, and to declare or cancel an
emergency.
(6)
The pilot and the controller shall be provided with the capability to exchange
messages which do not conform to defined formats (i.e. free text messages).
(7)
Unless specified by the appropriate ATS authority, voice read- back of CPDLC
messages shall not be required.
4.
Establishment of CPDLC
(1)
The controller and the pilot shall be informed when CPDLC has been successfully

established.
(2)
CPDLC shall be established in sufficient time to ensure that the aircraft is
communicating with the appropriate ATC unit.
(3)
The controller and pilot shall be informed when CPDLC is available for operational
use, at initial establishment, as well as on resumption of CPDLC after a failure.
(4)
The pilot shall be able to identify the air traffic unit providing the air traffic control
service at any time while the service is being provided.
(5)
When the airborne system detects that CPDLC is available for operational use,
it shall send the CPDLC downlink message element CURRENT DATA
AUTHORITY.
5.
Airborne-initiated CPDLC
(1)
When an ATC unit receives an unexpected request for CPDLC from an aircraft,
the circumstances leading to the request shall be obtained from the aircraft to
determine further action.
(2)
When the ATC unit rejects a request for CPDLC, it shall provide the pilot with the
reason for the rejection using an appropriate CPDLC message.
6.
ATC unit-initiated CPDLC
(1)
An ATC unit shall only establish CPDLC with an aircraft if the aircraft has no
CPDLC link established, or when authorised by the ATC unit currently having
CPDLC established with the aircraft.
(2)
When a request for CPDLC is rejected by an aircraft, the reason for the rejection
shall be provided using CPDLC downlink message element NOT CURRENT
DATA AUTHORITY or message element NOT AUTHORISED NEXT DATA
AUTHORITY, as appropriate. Local procedures shall dictate whether the reason
for rejection is presented to the controller. No other reasons for airborne rejection
of ATC unit initiation of CPDLC shall be permitted.
7.
Exchange of operational CPDLC messages
(1)
Controllers and pilots shall construct CPDLC messages using the defined
message set, a free text message or a combination of both.
(a)
When CPDLC is being used, and the intent of the message is included in
the CPDLC message set contained in the PANS- ATM, Appendix 5, the

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
associated message shall be used.
(b)
Except as provided by paragraph 11 (1) when a controller or pilot
communicates via CPDLC, the response shall be via CPDLC. When a
controller or pilot communicates via voice, the response shall be via voice.
(c)
Whenever a correction to a message sent via CPDLC is deemed necessary or
the contents of a message needs to be clarified, the controller or pilot shall
use the most appropriate means available for issuing the correct details or for
providing clarification.
(i)
When voice communications are used to correct a CPDLC message
for which no operational response has yet been received, the
controller’s or pilot’s transmission shall be prefaced by the phrase:
“DISREGARD CPDLC (message type) MESSAGE, BREAK” —
followed by the correct clearance, instruction, information or
request.
(ii)
When referring to and identifying the CPDLC message to be
disregarded, caution shall be exercised in its phrasing so as to avoid
any ambiguity with the issuance of the accompanying corrected
clearance, instruction, information or request.
Note.— For example, if SAS445, maintaining FL290, had been instructed via CPDLC to climb to
FL350, and the controller needs to correct the clearance utilizing voice communications, the
following phrase might be used:

SAS445 DISREGARD CPDLC CLIMB CLEARANCE MESSAGE, BREAK, CLIMB TO
FL310.
(iii)
If a CPDLC message that requires an operational response is
subsequently negotiated via voice, an appropriate CPDLC message
closure response shall be sent to ensure proper synchronisation of
the CPDLC dialogue. This could be achieved either by explicitly
instructing the recipient of the message via voice to close the
dialogue or by allowing the system to automatically close the
dialogue.
(2)
The composition of a CPDLC message shall not exceed five message elements,
only two of which may contain the route clearance variable.

(a)
The use of long messages or messages with multiple clearance elements,
multiple clearance request elements or messages with a combination of
clearances and information shall be avoided where possible.
Note.— Guidance material on the development of local operating procedures and CPDLC good
operating technique can be found in the Human Factors Guidelines for Air Traffic Management
(ATM) Systems (Doc 9758).
(3)
CPDLC ground systems and airborne systems shall be capable of using the
CPDLC message urgency and alert attributes to alter presentations in order to draw
attention to higher priority messages.
Note.— Message attributes dictate certain message handling requirements for the CPDLC user
receiving a message. Each CPDLC message has three attributes: urgency, alert and response
attributes. When a message contains multiple message elements, the highest precedence message
element attribute type becomes the attribute type for the entire message.

(a)
The alert attribute shall delineate the type of alerting required upon
message receipt. Alert types are presented in Table 9-1.

Table 9-1 Alert Attribute (uplink and downlink)

(b)
The response attribute shall delineate valid responses for a given message element.
Response types are presented in Table 9-2 for uplink messages and Table 9-3 for
downlink messages.

(i)
When a multi-element message requires a response, and the
response is in the form of a single message element, the response

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
shall apply to all message elements.

Note.— For example, a multi-element message containing CLIMB TO FL310 MAINTAIN
MACH.84, a WILCO response applies to, and indicates compliance with, bothelements of the
message.
(ii)
When a single message element clearance or any part of a multi-
element clearance message cannot be complied with, the pilot shall
send an UNABLE response for the whole message.
(iii)
The controller shall respond with an UNABLE message that
applies to all elements of the request when no element(s) of a single
or multi-element clearance request can be approved. The current
clearance(s) shall not be restated.

(iv)
When a multi-element clearance request can only be partially
accommodated, the controller shall respond with an UNABLE
message applying to all the message elements of the request and, if
appropriate, include a reason and/or information on when a
clearance may be expected.

Table 9-2. Response Attribute (uplink)

Type
Response required
Valid responses
Precedence
W/U
Yes
WILCO, UNABLE, STANDBY,
NOT CURRENT DATA AUTHORITY, NOT
AUTHORISED NEXT DATA AUTHORITY,
LOGICALACKNOWLEDGEMENT (only if
required), ERROR

1
A/N
Yes
AFFIRM, NEGATIVE, STANDBY,
NOT CURRENT DATAAUTHORITY, NOT
AUTHORISED NEXT DATAAUTHORITY,
LOGICALACKNOWLEDGEMENT (only if
required), ERROR

R

Yes
ROGER, UNABLE, STANDBY,
NOT CURRENT DATAAUTHORITY, NOT
AUTHORISED NEXT DATAAUTHORITY,
LOGICALACKNOWLEDGEMENT (only if
required), ERROR

3
Y
Yes
Any CPDLC downlink message,
LOGICALACKNOWLEDGEMENT (only if
required)
4
N
No, unless logical
acknowledgement
required
LOGICALACKNOWLEDGEMENT
(only if required), NOT CURRENT DATA
AUTHORITY, NOT AUTHORISED NEXT
DATAAUTHORITY, ERROR
5

Table 9-3. Response Attribute (downlink)

Type Response required
Valid responses
Precedence
Y
Yes
Any CPDLC uplink message,
LOGICAL
ACKNOWLEDGEMENT (only
if required)
1
N
No unless logical
acknowledgement
required
LOGICAL
ACKNOWLEDGEMENT (only
if required), MESSAGE NOT
SUPPORTED BY THIS ATC
UNIT, ERROR

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024

Note.— A separate CPDLC message (or messages) may subsequently be transmitted to respond
to those elements that can be accommodated.

(v) When all elements of a single or multi-element clearance request can be
accommodated, the controller shall respond with clearances corresponding
to each element of the request. This response shall be a single uplink
message.
Note.— For example, while messages containing multi-element clearance requests are to be
avoided, a multi-element downlink message containing the indicated message elements:

REQUEST CLEARANCE YQM YYG YYT YQX TRACK X EINN EDDF
REQUEST CLIMB TO FL350
REQUEST MACH 0.84
could be responded to with

CLEARED YQM YYG YYT YQX TRACK X EINN EDDF
CLIMB TO FL350
REPORT MAINTAINING
CROSS YYG AT OR AFTER 1150
NO SPEED RESTRICTION.
(vi) When a CPDLC message contains more than one message element and the response
attribute for the message is Y, when utilized, the single response message shall contain the
corresponding number of replies in the same order.

Note.— For example, a multi-element uplink message containing —

CONFIRM SQUAWK

WHEN CAN YOU ACCEPT FL410

could be responded to with

SQUAWKING 5525
WE CAN ACCEPT FL410 AT 1636Z
(4) When a ground or airborne system generates the CPDLC message ERROR, the reason
for the error shall be included in the message.
(5) The appropriate ATS authority shall select those message elements contained in PANS-
ATM, Appendix 5 that support operations in their airspace. Should an ATS authority
choose to select a subset of the message elements, and a received message does not
belong to this subset, the ATC unit shall respond by up linking the message element
MESSAGE NOT SUPPORTED BY THIS ATC UNIT.
(a)
Only the uplink messages appropriate to a particular control sector’s operations
shall be provided to the controller.
(b)
When considered necessary by the appropriate ATS authority, additional pre-
formatted free text messages shall be made available to the controller for those
occasions where the CPDLC message set contained in the PANS-ATM does not
provide for specific requirements. In such cases, a list of pre-formatted free text
messages shall be established by the appropriate ATS authority, in consultation
with operators and other ATS authorities that may be concerned.
(c)
Information concerning CPDLC message element subsets utilised and, if
applicable, any additional preformatted free text messages, shall be published in
Aeronautical Information Publications (AIPs).
8.
Transfer of CPDLC
(1) When CPDLC is transferred, the transfer of voice communications and CPDLC shall
commence concurrently.
(2) When an aircraft is transferred from an ATC unit where CPDLC is available to an ATC
unit where CPDLC is not available, CPDLC termination shall commence concurrent with
the transfer of voice communications.
(3)
When a transfer of CPDLC results in a change of data authority, and there are still
messages for which the closure response has not been received (i.e. messages

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
outstanding), the controller transferring the CPDLC shall be informed.
(4)
If the controller needs to transfer the aircraft without replying to any downlink
message(s) outstanding, the system shall have the capability to automatically send the
appropriate closure response message(s). In such cases, the contents of any
automatically sent closure response message(s) shall be promulgated in local
instructions.
(5)
When the controller decides to transfer the aircraft without receiving pilot responses
to any uplink message(s) outstanding, the ground system shall have the capability to
automatically end the dialogue for each message prior to the transfer.
(6)
The controller shall revert to voice communications to clarify any ambiguity
associated with the message(s) outstanding.
(7)
When a transfer of CPDLC does not result in a change of data authority, and there are
still messages outstanding, these messages shall either be forwarded to the appropriate
controller or shall be closed in accordance with local instructions and, if necessary,
letters of agreement.
9.
Display of CPDLC messages
ATC units utilising a CPDLC message contained in the PANS-ATM shall display the associated
text pertaining to that message as presented in the PANS-ATM, Appendix 5.
10.
Free text messages

(1) The use of free text message elements by controllers or pilots, shall be avoided.

(2) When the CPDLC message set contained in the PANS-ATM (Doc 4444) does not
provide for specific circumstances, the appropriate ATS Authority may determine that
it is acceptable to use free text message elements. In such cases, the appropriate ATS
Authority, in consultation with operators and other ATS authorities that may be
concerned, shall define display format, intended use and attributes for each free text
message element and publish them with relevant procedures in the AIPs.

(3) Free text message elements should be stored for selection within the aircraft or ground
system to
facilitate their use.

11.
Emergencies, hazards and equipment failure procedures
(1) When a CPDLC emergency message is received, the controller shall acknowledge receipt
of the message by the most efficient means available.
(2) When responding via CPDLC to a report indicating unlawful interference, uplink
message ROGER 7500 shall be used.
(3) When responding via CPDLC to all other emergency or urgency messages, uplink message
ROGER shall be used.
(4) When a CPDLC message requires a logical acknowledgement and/ or an operational
response, and such a response is not received, the pilot or controller, as appropriate, shall
be alerted.

12.
Failure of CPDLC
(1)
A CPDLC failure shall be detected in a timely manner.
(2)
The controller and pilot shall be alerted to a failure of CPDLC as soon as a failure
has been detected.
(3)
When a controller or pilot is alerted that CPDLC has failed, and the controller or
pilot needs to communicate prior to CPDLC being restored, the controller or pilot
shall revert to voice, if possible, and preface the information with the phrase:

CPDLC FAILURE

(4)
Controllers having a requirement to transmit information concerning a complete
CPDLC ground system failure to all stations likely to intercept shall preface such
a transmission by the general call ALL STATIONS CPDLC FAILURE, followed
by the identification of the calling station.
(5)
When CPDLC fails and communications revert to voice, all CPDLC messages

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
outstanding shall be considered not delivered and the entire dialogue involving the
messages outstanding shall be recommenced by voice.
(6)
When CPDLC fails but is restored prior to a need to revert to voice
communications, all messages outstanding shall be considered not delivered and
the entire dialogue involving the messages outstanding shall be recommenced via
CPDLC.
13.
Intentional shutdown of CPDLC
(1)
When a system shutdown of the communications network or the CPDLC ground
system is planned, a NOTAM shall be published to inform all affected parties of
the shutdown period and if necessary, the details of the voice communication
frequencies to be used.
(2)
Aircraft currently in communication with the ATC unit shall be informed by voice
or CPDLC of any imminent loss of CPDLC service.
(3)
The controller and pilot shall be provided with the capability to abort CPDLC.

14.
Failure of a single CPDLC message
When a controller or pilot is alerted that a single CPDLC message has failed, the controller or
pilot shall take one of the following actions, as appropriate:
(a)
via voice, confirm the actions that will be undertaken with respect to the related
dialogue, prefacing the information with the phrase:
CPDLC MESSAGE FAILURE;

(b)
via CPDLC, reissue the CPDLC message that failed.

15.
Discontinuation of use of CPDLC pilot requests
(1) When a controller requires all stations or a specific flight to avoid sending CPDLC
requests for a limited period of time, the following phrase shall be used:

((call sign) or ALL STATIONS) STOP SENDING CPDLCREQUESTS [UNTIL ADVISED]
[(reason)]
(2)
The resumption of the normal use of CPDLC shall be advised by using the
following phrase:

((call sign) or ALL STATIONS) RESUME NORMAL CPDLC OPERATIONS

Where the testing of CPDLC with an aircraft could affect the air traffic services being provided to the
aircraft, coordination shall be effected prior to such testing.

The Civil Aviation (Communications
Procedures Including Those with

PANS Status) Regulations,2024
