# Sender rules (checked 2026-12-23; US and mailbox providers only)

Recheck before sending. Non-US jurisdictions need their own check.

## US email (CAN-SPAM)
- Applies to B2B. Include a valid physical postal address and an opt-out; honor it within 10 business days. https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business

## Mailbox providers (stricter than law)
- Gmail, all senders: SPF or DKIM, valid PTR, TLS, spam rate below 0.3%. Over 5,000 messages a day to personal accounts: SPF, DKIM and DMARC, aligned From, one-click unsubscribe (List-Unsubscribe and List-Unsubscribe-Post) on marketing mail. Google tells senders not to buy addresses or mail people who did not sign up; say this risk to the user before drafting purchased-list outreach. https://support.google.com/a/answer/81126
- Yahoo bulk senders: SPF and DKIM, DMARC, one-click unsubscribe, unsubscribes honored within 2 days, spam rate below 0.3%. https://senders.yahooinc.com/best-practices/
- Outlook.com rejects unauthenticated high-volume mail (550 5.7.515). https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com

## Phone
- AI-generated or cloned voices count as artificial voice under the TCPA; consent rules apply. https://docs.fcc.gov/public/attachments/DOC-400393A1.txt

## LinkedIn
- No bots, extensions or AI agents to connect or message. Hand drafts to a person. https://www.linkedin.com/help/linkedin/answer/a1341387
