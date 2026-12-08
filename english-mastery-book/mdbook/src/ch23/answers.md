# Chapter 23 — Answers


<div class="callout callout-note">

**Note:** Back to the exercises: [Chapter 23 — Practice and Chapter Test](practice.md).

</div>


## Answer Key

### Answers to Exercise 23.1

Other good versions are possible.

1. Request: VPN access by tomorrow
2. Urgent: checkout failing in production – payments team needed on call now
3. Leave request: 23–24 November
4. Question: authentication method for the client API
5. 30-minute call on Thursday to review the test plan?
6. Acme dashboard weekly update – on track (Green)
7. Design doc for your review – feedback by Friday
8. Reminder: timesheets due Friday at 5 p.m.
9. Update: report delayed – new date Monday
10. FYI: power maintenance at the Prahladnagar office, Saturday 9 a.m.–1 p.m.

### Answers to Exercise 23.2

1. Could you send the documents by [date]? / Could you please send us the documents when you can?
2. Could you send me the logs? I need them to debug the issue.
3. Let me know if you have any questions.
4. Unfortunately, the deployment failed. (Then say what you're doing about it.)
5. Are you free for a quick call?
6. I've attached the report for your review.
7. Sorry for the trouble. / We're sorry for the inconvenience.
8. Could you reply by [time]? / Could you get back to me today?
9. Could everyone please submit their timesheets by Friday?
10. Thanks, I'll check.

### Answers to Exercise 23.3

Models:

1. Could you review the attached estimate and let me know by Thursday if it works for you?
2. Could you give me read access to the production logs? I need them to investigate ticket PAY-231.
3. Could you review PR #512 today? It needs to go into tomorrow's release.
4. Do you prefer design option A or B? If I don't hear back by Wednesday, I'll go ahead with A.
5. Could you send us the API base URL and the test credentials for your sandbox?
6. Could we have a 30-minute call on Thursday afternoon to discuss the test plan?
7. Could you approve my leave request for 23–24 November in the HR portal when you get a chance?
8. Is there any update on the security review? The client asked about it this morning.
9. Could you send the last three months' sales data as a CSV file by Monday?
10. Staging is down, and we have the client demo at 3 p.m. today. Could someone from DevOps look at it now?

### Answers to Exercise 23.4

1. I've attached the invoice. / Please find the invoice attached.
2. Could you reply by [date/time]?
3. Can we move the demo earlier, to Wednesday? / Can we bring the demo forward to Wednesday?
4. I'll be travelling next week. / I'll be out of town next week.
5. Could you please sign the change request?
6. I have a question about the API documentation.
7. We've received your file and will process it.
8. Please let me know once the deployment is done.
9. Let's discuss the timeline.
10. Please get back to me by Monday. / Please reply by Monday.
11. Dear Mr. Brown, / Hi Mike,
12. The update of the user table is pending. / We haven't updated the user table yet.

### Answers to Exercise 23.5

1. Karan to find the root cause of the 502 errors by Wed, 4 Nov.
2. Priya to email the client about the API credentials today (Tue, 3 Nov).
3. Krupa to share the final error-screen designs by Fri, 6 Nov.
4. Meera to update the project plan by Wed, 4 Nov.
5. Neha to run the regression suite on staging by Mon, 9 Nov.
6. Dev to ask IT about VPN access for new joiners by Fri, 6 Nov.
7. Rohan to share the evaluation results by Tue, 10 Nov.
8. Sarah to confirm budget approval for the OCR service by Thu, 5 Nov.

**Check:** each item has one owner, an action verb (*find, email, share, update, run, ask, confirm*) and a date. "Someone should talk to the client" became a named owner.

### Answers to Exercise 23.6

1. Hi! Quick question: where can I find the API documentation for the orders service? I couldn't find it in Confluence.
2. Sorry, I didn't quite follow — could you explain what you mean by "the old flow"? (Name the part you didn't understand.)
3. Sure, I'll take it — thanks. I'll update the ticket by the end of the day.
4. Does anyone have the Figma link for the new dashboard? (Post in the design channel without @channel; or ask the designer directly.)
5. The tests on CI are failing on main since the last merge (about 20 minutes ago). Is anyone already looking? If not, I'll start.
6. Hi Karan, any update on the export? The client asked about it this morning. Let me know if anything is blocking you.
7. Urgent: login is failing for all users since 2:10 p.m. IST. Can someone from the auth team join the incident call? Logs in the thread.
8. The payments service is throwing 500 errors on refund requests since 11 a.m. — full error log in the thread. Has anyone seen this before? (Then post the logs as a reply in the thread.)

### Answers to Exercise 23.7

**Model 1:**

```
Title: [Reports] Monthly sales total doesn't match order data for October

Environment:
- App version: 2.8.0
- Environment: production
- Customer: Acme Retail (account ID 4471)

Steps to reproduce:
1. Log in as an Acme admin user.
2. Go to Reports > Monthly Sales.
3. Select October 2026.

Expected result:
The total excludes refunded orders and matches the sum of October orders
in the orders table (query result attached).

Actual result:
The report shows a total about 3% higher. Refunded orders appear to be
counted as sales.

Frequency: Always, for months that include refunds.

Impact: The customer uses this report for monthly accounting; they noticed
the difference and have raised a complaint.

Notes: Last correct report was for August. Possibly related to the refunds
change in release 2.7.0 (ticket PAY-198).
```

Note on the model: if you include amounts, remember that Indian number grouping ("1,24,500") is fine for Indian readers, but a US or UK client expects "124,500".

**Model 2:**

```
- Tests fail with "connection refused": the test database container isn't
  running. Start it with docker compose up -d db, then run the tests again.
```

**Rubric (out of 10):** clear title with area, problem and condition (2); environment (1); numbered steps (2); expected and actual results both present (2); frequency and impact (2); factual, no blame (1).

### Answers to Exercise 23.8

**Model 1:**

```
Subject: Update: API documentation – new date Wednesday, 18 November

Hi Sarah,

I'm sorry for the delay on the API documentation. While reviewing it, we
found several endpoints with outdated examples, and we want to make sure
everything you receive is accurate.

The full documentation will be ready on Wednesday, 18 November. The
authentication section is ready now — I've attached it, so your team can
start the integration setup.

Best regards,
Riya
```

**Model 2:**

```
Subject: Leave request: 23–24 November

Hi Meera,

I'd like to request leave on Monday, 23 November and Tuesday, 24 November
(2 working days) for my cousin's wedding in Vadodara.

My current ticket will be finished and merged by Friday, 20 November. Neha
has kindly agreed to cover my code reviews while I'm away, and I'll leave
notes in the open PRs.

Please let me know if this works.

Thanks,
Krupa
```

**Model 3:**

```
Subject: Escalation: staging firewall not opened – integration testing blocked

Hi Sameer,

I'd like to escalate a delay with the client's IT team, as it's now
blocking integration testing for the release.

Background:
- We requested the firewall change for our staging server on 26 October.
- We followed up on 29 October and 2 November, but haven't had a reply.
- Integration testing needs about five working days and can't start until
  the firewall is open.

What we need: could you raise this with the client's project manager, so
the change is done by Friday, 6 November? Otherwise, we'll need to move the
release date by about a week.

Happy to discuss on a call.

Best regards,
Hetal
```

**Rubric (out of 10 for each email):** subject line with topic and action (2); purpose in the first two lines (2); specific dates and a clear ask (2); right tone — polite, no blame, no over-apology (2); short paragraphs and correct length (1); correct punctuation and sign-off (1).

(Note: in Model 1, "Wednesday, 18 November" assumes the original Friday was 13 November. Use the real dates in your own email.)

### Answers to Exercise 23.9

1. I've attached the updated estimate.
2. Could you let me know by Thursday whether this works for you?
3. I'm sorry for the delay. / Sorry for the delay.
4. The new delivery date is Tuesday, 17 November.
5. I'd like to request leave from 16 to 18 November.
6. Parth will handle anything urgent while I'm away.
7. Here's a short summary of yesterday's meeting.
8. Please let me know if I've missed anything.
9. No rush — take a look whenever you get a chance.
10. The upload fails when the file is larger than 10 MB.
11. Expected result: the file uploads successfully.
12. Thanks for the feedback — I'll use the template from now on.

### Answers to Exercise 23.10

1. શું તમે શુક્રવાર સુધીમાં document જોઈ શકશો?
2. મારા નીચેના email અંગે ફરી યાદ અપાવવા લખું છું.
3. Project 20 November ના release માટે સમયસર ચાલી રહ્યો છે.
4. કૃપા કરીને thread માં જવાબ આપો.
5. કમનસીબે, હું શનિવારે જોડાઈ શકીશ નહીં.
6. તારીખ લખતી વખતે મહિનાનું નામ શબ્દમાં લખો.

### Answers to Exercise 23.11

1. Hi Priya, can you send the report? (No space before the comma or question mark.)
2. I've attached the document for your review.
3. Quick update: the server is down. / I'm writing to let you know that the server is down. ("Inform" needs an object: "inform you that".)
4. Could you reply by 3 p.m. today? ("Revert back" repeats the idea, and "at the earliest" has no clear deadline.)
5. The API and its documentation are ready.
6. I will share the details tomorrow. / I'll share the details tomorrow.
7. Please review the attached design.
8. The build failed, and I'm checking it. / The build failed. I'm checking it.
9. Let's discuss this in tomorrow's meeting. ("Let's" = let us; "discuss" takes no "about".)
10. Can we move the call earlier, to 3 p.m.?
11. Thanks for the quick reply!
12. Please check and let me know.
13. The meeting is on Tuesday, 10 November, at 4 p.m. IST (5:30 a.m. Eastern Time). (Month in words; time zone added.)
14. I have a question about the invoice.
15. Hi Mike, I've attached the invoice for October. Best regards, [Name]
16. We've received your file and will process it.

### Answers to Exercise 23.12

There is no fixed answer — the emails are yours. **Model of a typical improvement:**

- Before: "I am writing this mail to inform you that as per our discussion the needful has been done regarding the database access."
- After: "Quick update: as we discussed, I've given you read access to the reporting database."

**Rubric:** one point per checklist item (4). If you couldn't find anything to improve, ask a colleague to read one email and tell you which sentence was hardest to follow.

### Answers to Exercise 23.13

**Model written version (from a spoken update):**

```
Summary: Green – search feature on track for 20 November.

Done:
- Hybrid search live on staging; relevance improved in our tests.
- Load test passed for 200 requests per second.

Next:
- Reranking experiment; analytics events.

Risks: None this week.
Decisions needed: None.
```

**Rubric:** one point per checklist item (4). Most learners find their written version is about half the length of their spoken one — that's normal and good.

### Answers to Exercise 23.14

**Model spoken summary:** "Before we finish, let me quickly summarise. We decided to switch to the new OCR service and keep the pilot date of 20 November. Action items: Rohan will integrate the OCR service by Friday; Hetal will re-run the evaluation by next Tuesday; and Mike will confirm the vendor approval by Thursday. Still open: whether we support handwritten notes — Sarah will check. I'll send this in writing after the call."

**Rubric:** one point per checklist item (5).

### Answers to Exercise 23.15

**Model call:**

"Hi Sameer, do you have five minutes? I'd like to discuss a risk on the release.

It's about the firewall change on the client side. We requested it on 26 October and followed up on the 29th and on 2 November, but we haven't heard back from their IT team. Integration testing needs about five working days, and we can't start until the firewall is open. So if it isn't done by Friday, the release will probably slip by about a week.

Could you raise it with their project manager this week? If that's difficult, the alternative is to move the integration to the next release and go ahead with the other features.

Thanks. I'll send you a short email with the dates, so you have it in writing."

**Rubric:** one point per checklist item (5).

## Chapter Test Answers

### Part A

1. b — topic and action are clear.
2. a — modern and widely used.
3. b — gets straight to the point.
4. b — specific date.
5. b — greeting and question together.
6. b — one owner, one action, one date.
7. b — "10/11" means October 11 in the US.
8. a — thanks and action, not defence.

### Part B

9. I've attached the report.
10. Could you please [specific action]? (e.g. "Could you please approve the request?")
11. Can we move the meeting earlier? / bring the meeting forward?
12. I have a question about the invoice.
13. Please reply. / Please get back to me.
14. Please check it.
15. I'll be travelling tomorrow. / I'll be out of town tomorrow.
16. Please let me know when it's done.

### Part C (1 mark for the main correction, 1 for a fully correct sentence)

17. Hi Neha, did you get my email?
18. The service and its database are down.
19. Let's discuss the estimate tomorrow.
20. I have attached the file. Please check it. / I've attached the file — please check it.
21. Please find the updated plan attached. / I've attached the updated plan.
22. The test failed, and I'm fixing it. / The test failed. I'm fixing it.

### Part D (2 marks each: 1 for content, 1 for natural, polite language)

23. Leave request: 1–2 December
24. Could you review and approve the design doc by Friday, 13 November?
25. Neha to share the test results by Mon, 9 Nov.
26. Hi team, quick question: where can I find the deployment runbook for the payments service? I couldn't find it in the wiki.
27. [Auth] Password-reset email not sent when the email address contains capital letters
28. Just following up on my request below — could you give me access to the reporting database when you get a chance?
29. Sure, I'll take it — thanks for letting me know!

### Part E (10 marks)

**Model:**

```
Subject: Orders API update – 30 Oct: production API key needed by 11 Nov

Hi Mike,

Here's this week's update on the Orders API.

Done this week:
- Pagination for all list endpoints.
- Filters by date, status and customer.

Next week:
- Rate limiting for public API keys.

Risk:
- We still need the production API key. If we receive it by Wednesday,
  11 November, we can start end-to-end testing as planned. If it comes
  later, testing and the release will move by the same number of days.

Please let me know if you have any questions.

Best regards,
Karan
```

**Marking:** subject line with status/risk (2); clear structure with done/next/risk (3); specific date and impact for the risk (2); polite, neutral tone (2); correct punctuation and sign-off (1).

**Scoring:** 46–52: excellent. 36–45: pass — review the parts where you lost marks. Below 36: repeat sections 23.1, 23.3 and 23.11, redo Exercises 23.3 and 23.11, and retake the test in three days.
