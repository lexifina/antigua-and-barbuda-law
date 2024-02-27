24. LINK LAYER PROTOCOLS AND SERVICES
(1) General information

(a) Functionality. The VDL link layer shall provide the following sublayer functions:

a) media access control (MAC) sublayer, which requires the use of the carrier
sense multiple access (CSMA) algorithm for Mode 2 or TDMA for Mode
3;

b) a data link service (DLS) sublayer:

1) for Mode 2, the DLS sublayer provides connection-oriented point-to-
point links using data link entities (DLE) and connectionless broadcast
link over the MAC sublayer; and

2) for Mode 3, the DLS sublayer provides acknowledged
connectionless point-to-point and point-to-multipoint links over a
MAC sublayer that guarantees sequencing; and

c) a VDL management entity (VME), which establishes and maintains DLEs
between the aircraft and the ground-based systems using link management
entities (LME).

(b) SERVICE

(i) Connection-oriented. The VDL Mode 2 link layer shall provide a reliable
point-to-point service using a connection-oriented DLS sublayer.

(ii) Connectionless. The VDL Mode 2 and 3 link layers shall provide an
unacknowledged broadcast service using a connectionless DLS sublayer.

(iii) Acknowledged connectionless. The VDL Mode 3 link layer shall provide an
acknowledged point-to-point service using a connectionless DLS sublayer
that relies upon the MAC sublayer to guarantee sequencing.

(2) MAC sublayer

(a) The MAC sublayer shall provide for the transparent acquisition of the shared
communications path. It makes invisible to the DLS sublayer the way in which
supporting communications resources are utilized to achieve this.

(3) Data link service sublayer

(a) For Mode 2, the DLS shall support bit-oriented simplex air-ground communications
using the aviation VHF link control (AVLC) protocol.

(b) For Mode 3, the DLS shall support bit-oriented, priority based, simplex air-ground
communications using the acknowledged connectionless data link (A-CLDL)
protocol.

(4) VDL management entity

(a) Services. The VME shall provide link establishment, maintenance and disconnection
services as well as support parameter modification. Specific VME services,
parameter formats and procedures for Modes 2 and 3 are contained in the Manuals
on VDL Mode 2 and Mode 3 Technical Specifications.
