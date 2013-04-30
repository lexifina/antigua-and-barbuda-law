FEES AND PENALTY SCHEDULE
Table A - Fees
  56
Column I                                                                                   Column II                    Column III
 SERVICE                                                                                    FEE                          FREQUENCY
 ECACH Membership
 New Entrance
$8,000
At entry
 Exit
$3,000
At exit
 Annual Membership
$3,000
Annually on 15th January
 ECACH Transactions
 Origination of Low value X9 Transactions
$0.15
Per transaction
 Origination of Large Value X9 Transactions
$0.15
Per transaction
(over $150,000)
Origination of electronic funds transfer
$0.15
Per transaction
Transactions
(including Pre-Notes)
Reversing File
$500
Per file
Delay of Clearing Session
$1,000
Per incidence
eTokens
New or replacement of lost or broken eToken
$300
Each
eToken Unlock Request
$200
Perincidence
Information Request and Troubleshooting
Information Request - Reproduction of historical
$200
Per hour
information that was accessible to a participant

(ii)
Preauthorised Payment: A preauthorised payment is a debit application.  Compa-
nies with existing relationships with the customers may participate in the electronic
funds transfers through the electronic transfer (Direct Debit) of payment entries.
Through standing authorisations, the customer grants the company authority to
initiate periodic charges to his or her account as bills become due.  This concept is
especially applicable in situations where the recurring bills are regular and do not
vary in amount such as insurance premiums and loan instalments.  Preauthorised
payments may also be used for bills where the amount does vary, such as utility
payments.
(c)
CCD/CCD+ – Corporate Credit or Debit: This application can be either a credit or a debit
application where funds are either distributed or consolidated between corporate enti-
ties or government entities.  This application can serve as a stand-alone funds transfer
between corporate or government entities, or it can support a limited disclosure of
information when the funds are being transferred between organizations (that is sister
companies) under the same group.
(d)
CTX – Corporate Trade Exchange: This application supports the transfer of funds (debit
or credit) with a trading partner relationship in which business payment remittance infor-
mation is sent with the funds transfer.  The payment-related information is placed in
multiple addenda records in a format agreed to by the parties and the ECACH.
(e)
IAT – International ACH: This application supports the cross-border transfer of funds (debit
or credit) by a customer or business to pay another customer or business in another territorial
jurisdiction.
(f)
ADV – Automated Accounting Advice
(g)
COR – Automated Notifications of Change or Refused Automated Notification of   Change
(h)
Returns – Returns, Dishonoured Returns, Contested Dishonoured Returns
(i)
Pre-notifications – 0.01 dollar test file for credit or debit transactions
(j)
File Acknowledgments – ECACH acknowledgment of file status
ANSI X9.100-187 Standards
(4) The full ANSI X9.100-187 Standards for cheque images will provide a structure to facilitate
electronic exchange of cheque related data and images for the purpose of forward cheque present-
ment, return item notification, and returns processing with the following modifications—
(a)
In order to allow for domestic multicurrency clearing and settlement, Field 13 in the File
Header Record will be a mandatory field used to indicate currency code.
  50
(e)
The ECACH will send an email alert to the receiving participant directing them to the
receipt of a large value eligible item.
(f)
Each item in all other sessions will have a twenty four hour return timeframe from
settlement.  Banks must dispose items within twenty four hours of settlement or they
will become final and irrevocable.
(7) Holiday calendar
In order to facilitate an efficient ECACH a holiday calendar shall be established for each territory
and a master holiday calendar is established to reflect the common holidays for all countries.  On
the holidays noted in the master holiday calendar the ECACH will be closed, that is, no process-
ing or settlement will take place.  The master holiday calendar is as follows—
(a)
New Year’s Day – January 1 or next business day;
(b)
Good Friday;
(c)
Easter Monday;
(d)
Whit Monday;
(e)
Christmas Day – December 25th or the next business day; and
(f)
Boxing Day – December 26th or the next business day.

(b)
The three character ISO Currency Code for EC dollars and US dollars will be used.
(c)
The Central Bank is not using a check digit with the bank routing number scheme.  A
trailing zero will be used in any 9 Digit Routing Number field, a zero will be used in
any Payer Bank Routing Number Check Digit field and no modulus verification checks
will be employed.
(d)
“Return Code P” will be used to identify an operator return at the end of day if the
receiving participant does not have enough collateral to cover the payment.
Failure to meet standards
(5) Where a system participant fails to meet the standards as prescribed by these Rules the batch
or file which does not meet the standards may be rejected by the operator. A receiving participant
may return individual entries which do not meet the standards
