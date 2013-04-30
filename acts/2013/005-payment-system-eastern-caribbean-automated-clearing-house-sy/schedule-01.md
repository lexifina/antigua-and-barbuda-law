SCHEDULE 1
Rules (5(1), (2), (3), 131, 33, 86, 87,
 102, 104, 108, 113, 118, 121, 132,
135, 138, 145, 147, 161, 166,
168, 169, 172, 173)
File Specifications
(1) The ECACH System shall comply with the full ANSI X9.100-187 Standards for cheque image
exchange and the NACHA Standard for electronic payment files. However, modifications have been
made to accommodate the needs of the Currency Union.
NACHA Standard
(2) The Full NACHA Standard for the electronic payment files shall be accepted and processed by
the ECACH system with the following modifications—
(a)
In order to allow for domestic multicurrency clearing and settlement, the Reference Field
in the File Header Record will be a mandatory field used to indicate currency code.  The
“three character” ISO Currency Code for EC dollar and US dollar will be used.
(b)
The Central Bank is not using a check digit with the bank routing number scheme.  A
trailing zero will be used in any 9 digit Routing Number field, a zero will be used in any
Bank Routing Number Check Digit field and there will be no validation on the check digit.
(c)
An additional operator code is being added “R62 – originating participant exceeds collat-
eral” to identify an operator return at the end of day if the originating participant does not
have enough collateral to send the payments.
NACHA Standard entry class codes
(3) The following NACHA Standard entry class codes shall be used for processing—
(a)
CIE – Customer Initiated Entry: Customer initiated entries are limited to credit applications
where the customer initiates the transfer of funds to a person for payment of funds owed
to that company or person. Typical examples of these entries are utility bills and other
internet banking product payments.
(b)
PPD – Prearranged Payment or Deposit Entry.
(i)
Direct Deposit: Direct deposit is a credit application that transfers funds into a
customer’s account at the receiving participant.  The funds being deposited can
represent a variety of products such as payroll, remittances, interest, pension and
dividends refunds.
49
