# Sender rules (checked 2026-12-24; US and mailbox providers only)

Recheck before sending. Non-US jurisdictions need their own check.

## US email (CAN-SPAM)
- Applies to B2B. Include a valid physical postal address and an opt-out; honor it within 10 business days. https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business

## Mailbox providers (stricter than law)
- Purchased or scraped lists: Google tells senders not to buy addresses or mail people who did not sign up, and Yahoo says not to purchase lists. Tell the user this risk before drafting.
- Gmail, mail to personal accounts (@gmail.com, @googlemail.com) only; these rules do not apply to mail sent to Google Workspace accounts. All senders: SPF or DKIM, valid forward and reverse DNS, TLS, spam rate below 0.3%. At 5,000 or more messages a day: SPF, DKIM and DMARC, aligned From, and, on marketing mail, one-click unsubscribe (List-Unsubscribe and List-Unsubscribe-Post) plus a visible unsubscribe link. Google recommends honoring unsubscribes within 48 hours; bulk senders that do not are ineligible for delivery support. https://support.google.com/a/answer/81126 and https://support.google.com/a/answer/14229414
- Yahoo, all senders: SPF or DKIM, valid forward and reverse DNS, spam rate below 0.3%. Bulk senders: SPF, DKIM and DMARC, aligned From, one-click unsubscribe on marketing mail plus a visible unsubscribe link, unsubscribes honored within 2 days. https://senders.yahooinc.com/best-practices/
- Outlook.com, Hotmail, Live and MSN: senders of 5,000 or more messages from one From domain need SPF and DKIM to pass and an aligned DMARC record; otherwise mail is rejected (550 5.7.515). https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com

## Phone
- AI-generated or cloned voices count as artificial voice under the TCPA; consent rules apply. https://docs.fcc.gov/public/attachments/FCC-24-17A1.txt

## LinkedIn
- No unauthorized crawlers, bots, extensions or AI agents to scrape, connect or message. Hand drafts to a person. https://www.linkedin.com/help/linkedin/answer/a1341387
