# Chapter 21 — Answers


<div class="callout callout-note">

**Note:** Back to the exercises: [Chapter 21 — Practice and Chapter Test](practice.md).

</div>


## Answer Key

### Answers to Exercise 21.1

1. returns
2. store
3. hits
4. run
5. times (*times out* = stops waiting after a set time)
6. add
7. scale
8. paginate
9. reduce
10. expose

### Answers to Exercise 21.2

Many good answers are possible. These are models. Your answer is good if it (a) uses a question or suggestion, not a command, (b) gives a reason, (c) uses a suitable label, and (d) talks about the code, not the person.

1. nit: Could we give this variable a more descriptive name, like *invoice_total*? I wasn't sure what *x* meant at first.
2. suggestion: This function does quite a lot — validation, saving and sending the email. What do you think about splitting it into smaller functions? They'd be easier to test.
3. question: Is there a reason we're not using the existing date helper in utils? It already handles timezones, so it might save us some code.
4. blocking: I think this might fail when the list is empty — the index on line 42 would raise an error. Could we add a check for that case?
5. Could we add a test for this? Especially the case where the payment fails — that's the one most likely to break later.
6. nit: Could we use the logger here instead of print? Then the message goes to our log dashboard and we can control the level.
7. I'm a bit worried about performance here: this query scans the whole orders table. Would an index on customer_id help? Happy to look at the query plan together.
8. nit: Is this commented-out code still needed? If not, could we remove it? It's always in the Git history if we need it.
9. blocking: What happens if the API call times out or returns a 500? Could we add error handling, and maybe a retry, so the user gets a clear message?
10. Really nice refactor — splitting this into three small functions makes it much easier to follow, and the names explain exactly what each one does. Thanks!

**Why not "Rename this variable, please"?** Adding "please" to a command helps a little, but it is still a command with no reason. The reviewer's reason ("I wasn't sure what x meant") is what makes the comment useful.

### Answers to Exercise 21.3

Models (other wordings are fine if all three parts — X, Y, Z — are clear):

1. I'm blocked on VPN access. I've restarted my laptop and reinstalled the VPN client, but I still can't connect. Dev, could you check whether my account is active?
2. I'm blocked on the client's test data. I've emailed their team twice, but I haven't heard back. Priya, could you mention it on today's client call?
3. I'm blocked on the CI pipeline — it fails at the Docker build step. I've cleared the cache and re-run it twice. Karan, could you take a look? It might be related to yesterday's Dockerfile change.
4. I'm blocked on the designs for the error states. I've checked Figma, but I couldn't find them. Krupa, could you share them by Wednesday, so I can finish the UI this week?
5. I'm blocked on the GPU quota on AWS. I requested an increase on Monday, and it's waiting for approval. Could you approve it when you get a chance? I can't start the training run until then.
6. I'm not clear on the export format, so I can't start yet. I've read the ticket and asked in the channel, but there's no answer so far. Sameer, could we have a quick ten-minute call today?
7. I'm blocked by the vendor's sandbox rate limit. I've reduced the test requests and added delays, but the tests still get throttled. Rohan, could you ask the vendor for a higher limit?
8. I'm blocked because my staging database password has expired. I tried the reset link, but it shows an error. Could someone from the infra team reset it for me?

**Note:** "I've tried…" uses the present perfect because the effort is relevant now. You can also use the simple past with a time: "I emailed them on Monday."

### Answers to Exercise 21.4

Correct order: **D, H, F, B, I, A, J, G, C, E**

1. D — **First**, the user selects a PDF…
2. H — The app sends the file to our upload API, **which** checks…
3. F — **If** the file is too large, …
4. B — **Otherwise**, the API stores the file…
5. I — **Then** the API pushes a job onto the queue…
6. A — A worker picks up the job… (no connecting word; the new subject "a worker" moves the story forward)
7. J — **Once** the text is extracted, …
8. G — **After that**, the worker saves the embeddings…
9. C — **Finally**, the worker updates the status…
10. E — **Meanwhile**, the app checks the status…

**Also acceptable:** E can come straight after I, because "meanwhile" describes what the app does while the worker is busy. Putting it at the end is also natural, as a final note about the user's side.

### Answers to Exercise 21.5

1. **latency** — it is about how long one request takes.
2. **throughput** — it is about how many orders the system handles per second.
3. **flaky** — the result changes even though the code didn't change.
4. **a regression** — it worked before and broke after a change. (A flaky test fails randomly; this fails consistently since the release.)
5. **workaround** — it is a temporary way around the problem, not the reason for it.
6. **precision** — of the 50 emails the model flagged, 45 were correct: 90 percent precision. (A common wrong answer is "recall", but recall needs the total number of real spam emails.)
7. **recall** — of the 100 real spam emails, the model found 45: 45 percent recall.
8. **inference** — the model is already trained; now it is being used.
9. **a hallucination** — the model produced false, invented content. Overfitting is about a model doing well on training data but badly on new data.
10. **embeddings** — embeddings represent meaning as numbers. Tokens are just small pieces of text.
11. **blocking:** — building SQL from user input allows SQL injection, a security problem that must be fixed before merging.
12. **nit:** — it is a tiny style point.

### Answers to Exercise 21.6

Models. Your version is good if it covers all the notes, uses results ("I've finished…"), and takes 30–45 seconds aloud.

1. "Yesterday I finished the login API and opened a PR. Today I'll go through the review comments, and then I'll start on the password reset flow. No blockers."
2. "Yesterday I tested search on iOS and logged two bugs. Today I'll retest the fixes and run the regression suite. One blocker: we don't have an iPad for testing at the moment. Does anyone know if there's one available, or should I raise a request?"
3. "I ran the eval on the new prompt. Accuracy went up, but cost also went up by about 20 percent, because the prompt is much longer. Today I'm going to try a shorter version to see if we can keep the accuracy and bring the cost down. No blockers."
4. "Not much progress on my ticket yesterday — most of my day went into the client workshop. Today I'm back on the CSV import, full time."
5. "I continued with the migration script. It's taking longer than I expected, because a lot of old records have empty values. I'll keep going today and give a new estimate on Thursday. I need one decision from Sameer: should we skip records with empty values or fill them with a default? Sameer, can we talk after the stand-up?"
6. "I was on call yesterday. We had one alert at night — the log server's disk was full. I cleaned up the old logs, and it's fine now. Today I'm picking up a ticket to add a disk-space alert, so we get warned before it fills up again."
7. "Yesterday I paired with Neha on her Docker problem, and we fixed it. Today I'm back on my own ticket, the notifications feature. Just a reminder: I'm on leave tomorrow. I'll put my notes in the ticket before I log off."
8. "We still don't have the API keys from the client, so yesterday I built mocks so I could keep moving. Today I'll continue with the mocks. The blocker is the keys — Priya, could you chase the client for them today?"

### Answers to Exercise 21.7

Models. Good answers start with the effect on the listener and avoid unexplained jargon.

1. "Pages now load much faster — about six times faster for most customers. We did this by keeping frequently used information ready, a bit like keeping the chai masala next to the stove instead of in the storeroom."
2. "Last night's update didn't go live because one setting was wrong. Nothing broke for customers. We've corrected the setting and will release it again tonight."
3. "Before we add new features to billing, we need about two weeks to clean up the existing code. It's like repaying a loan: if we don't, every new feature will take longer and be riskier."
4. "The assistant gave a wrong answer because it looked at the wrong documents before answering — like a student in an open-book exam who opens the wrong chapter. We're improving how it finds the right pages."
5. "The other company's system only lets us send 100 requests a minute. So during busy times, some updates take a little longer. We've asked them about a higher limit."
6. "Two orders for the last item came in at almost the same moment, and the system accepted both. That's why we sold a few items we didn't have. We've fixed it so the system now handles one order at a time for each item."
7. "We're splitting one big application into several smaller ones. That way, we can update one part — say, payments — without touching or risking the rest."
8. "When the system says a payment is fraud, it's usually right. But it's missing a lot of real fraud. So it's accurate but not thorough yet, and we're working on catching more cases."

### Answers to Exercise 21.8

1. I'm a backend developer on the payments team. (*on* the team is more natural than *in* the team in American English; both are heard in British English.)
2. The bug reproduces on staging, but not locally. / I can reproduce the bug on staging, but not locally.
3. The root cause was an incorrect timezone conversion.
4. Until the fix is deployed, users can refresh the page as a workaround.
5. I'm blocked on access to the staging database. / I'm blocked because I don't have access to the staging database.
6. I've tried resetting my password, but I'm still getting an error. (Not "error is still coming".)
7. Could you give me access to the staging database?
8. I don't think I'll be able to finish the whole feature by Friday. (Not "I think I won't be able to" — English prefers putting the negative on "think".)
9. What do you mean by "real-time" — within a second, or within a few minutes? / Could you clarify what you mean by "real-time"?
10. Just to make sure I understand: you'd like the export to include cancelled orders too, right?
11. Good catch, thanks! I've fixed it in the latest commit.
12. Could we split this function into two smaller ones?
13. The larger model gives better answers, but it's slower and more expensive.
14. Can we talk about this after the stand-up? / Shall we take this offline?

### Answers to Exercise 21.9

Other natural versions are fine.

1. Migration નું લગભગ અડધું કામ થઈ ગયું છે.
2. આ test ભરોસાપાત્ર નથી (flaky છે); પાંચમાંથી લગભગ એક વાર fail થાય છે.
3. ગઈકાલના deployment પછી latency વધી ગઈ છે.
4. તમે મને એક ઉદાહરણ આપી શકશો?
5. મારે એક જોખમ તરફ ધ્યાન દોરવું છે: client ના data માં અમારી ધારણા કરતાં વધુ edge cases છે.
6. Model જવાબ આપતાં પહેલાં અમારા documents વાંચે છે — જાણે open-book પરીક્ષા હોય.
7. મને હજુ થોડી ચિંતા છે, પણ હું આ નિર્ણય સાથે આગળ વધવા તૈયાર છું.
8. મારી વાત સ્પષ્ટ સમજાય છે ને?

### Answers to Exercise 21.10

1. I'm Karan. I've been working in the backend team for three years. ("Myself Karan" is not used; "since" needs a point in time, "for" needs a period.)
2. Yesterday I fixed the login bug. (Finished time "yesterday" → simple past.)
3. Could you give me some feedback on my PR? ("Feedback" is uncountable.)
4. The data is stored in S3. (No "datas".)
5. I have a question about the API. ("Doubt" may sound like disbelief to international colleagues.)
6. The app crashes when a user uploads a large file. (No "getting"; add the article "a".)
7. The request first goes to the gateway, which sends it to the service. (Present simple and "the"; "which" joins the ideas.)
8. I haven't been able to reproduce it since this morning. (Present perfect with "since".)
9. We trained the model on 5,000 examples.
10. Could you review my PR when you get a chance? It's blocking the release, so today would be great. ("Do the needful" and "ASAP" can sound unclear or pushy internationally.)
11. We're seeing the error again after the release. / The error is back after the release.
12. Today I'm going to test the export API. (Simpler and more natural than "doing the testing of".)
13. I wrote a lot of code for this feature. ("Code" is uncountable.)
14. The model hallucinates on pricing questions. / The model produces hallucinations for pricing questions.
15. Did you understand my explanation? Better with a client: Am I explaining this clearly? (After "did", use the base verb "understand".)
16. I agree with Rohan's approach. ("Agree" is a verb; no "am".)

### Answers to Exercise 21.11

**Model 15-second introduction (data analyst):** "Hi, I'm Anjali. I'm a data analyst on the growth team. I build dashboards and analyse how customers use our app."

**Model 60-second introduction (ML engineer, service company):** "Hi, I'm Rohan. I'm an ML engineer at a service company on SG Highway. For the last year, I've been working with a UK insurance client on a claims assistant. It reads claim documents and suggests the next step to the claims team. I mainly work on the retrieval and evaluation parts — I build the pipelines that find the right policy sections, and I run evaluations before every release, so we know the quality hasn't dropped. Before this, I worked on classical ML models for fraud detection. What I like about my current work is that the results are very visible: last month, the claims team told us the assistant saves them a lot of reading time every day."

**Rubric (score yourself out of 10):**

- Starts with name and role, no "Myself" (2 marks)
- Team or product mentioned (1 mark)
- Regular work in present simple (2 marks)
- Current project or recent work with present perfect continuous (2 marks)
- One concrete, modest achievement (1 mark)
- Time within the target range, calm pace (2 marks)

8–10: ready for real use. 5–7: practise two more days. Below 5: re-read section 21.1 and use the model as a frame.

### Answers to Exercise 21.12

**Model (document-upload feature, about two minutes):**

"Let me start with the big picture. This feature lets users upload PDFs and later ask questions about them. There are three main parts: the React app, the upload API, and a background worker.

First, the user selects a PDF and clicks Upload. The app sends the file to our upload API, which checks the file type and size. If the file is too large, the API returns an error, and the app shows a message. Otherwise, the API stores the file in S3 and creates a record in PostgreSQL with the status 'pending'. Then it pushes a job onto a queue and immediately returns a job ID. We do it this way so that the user doesn't wait while we process the file.

A worker picks up the job and runs OCR on the file. Once the text is extracted, it splits the text into chunks, generates embeddings, and saves them in the vector database. Finally, it updates the status to 'ready'. Meanwhile, the app checks the status every few seconds and shows 'Ready' when it's done.

Does that make sense so far? I'm happy to go deeper into the worker, because that's where most of the complexity is."

**Rubric:** Use the success checklist in the exercise. Give yourself 1 mark per item (6 marks). 5–6 marks: excellent. If you missed "design choice", practise adding one "because" or "so that" sentence.

### Answers to Exercise 21.13

Use your written answers to Exercise 21.6 (and the models in its answer key) as the content. The skill being tested here is **delivery**.

**Self-review questions after each recording:**

- Did I start speaking within two seconds, without "So… umm… basically…"?
- Did I sound like I was talking, not reading?
- Could a listener repeat my main point and my blocker after hearing it once?

If you answer "no" to any, say the same update again immediately, focusing on that point only.

### Answers to Exercise 21.14

**Model for Part 1:**

**Tech lead:** I think we should rewrite the frontend in the new framework before the release. The current code is messy.

**You:** I see the benefit — the current code is hard to work with, and I agree we need to fix it. But I'm concerned about doing it right now, for two reasons. First, the release is in five weeks, and a full rewrite would take at least that long. Second, we'd have to retest every screen, and our QA team is already busy with the release tests.

**Tech lead:** But if we don't do it now, we never will.

**You:** That's a fair point. What do you think about this: we keep the current framework for this release, and we write all new screens in a way that's easy to move later. Then, straight after the release, we plan the migration screen by screen, starting with the dashboard.

**Tech lead:** Okay, that's reasonable. Can you write up the plan?

**You:** Sure. So it sounds like we're keeping the current framework for this release and starting the migration in the next quarter. I'll share a plan by Friday.

**Model for Part 2:** "Yes, the client will get the new features on time. We discussed rebuilding the screens with newer technology, but doing it now would be like renovating the kitchen the week before a family wedding. So we'll finish the release first, and then improve the code step by step afterwards."

**Rubric:** One mark per checklist item (6 marks). Pay special attention to the first item: acknowledging the other view first makes disagreement sound respectful.

### Answers to Exercise 21.15

**Key points to check in your recording:**

1. CACHE = /kæʃ/, exactly like "cash".
2. QUEUE = /kjuː/, exactly like the letter Q — one syllable.
3. Kubernetes = /ˌkuːbərˈnɛtiːz/ — four syllables, stress on NET.
4. nginx = "engine-x", /ˌɛndʒɪn ˈɛks/.
5. developer = /dɪˈvɛləpər/ — stress on VEL, not DE.
6. analysis = /əˈnæləsɪs/ — stress on NAL.
7. schema = /ˈskiːmə/ — "sk", not "sh".
8. update (verb) = /ʌpˈdeɪt/ — stress on DATE.
9. throughput = /ˈθruːpʊt/ — "th" with the tongue between the teeth.
10. MySQL = /ˌmaɪ ˌɛs kjuː ˈɛl/ and Postgres = /ˈpoʊstɡrɛs/.

If a word still sounds unclear, slow it down syllable by syllable, then speed up: "de… VEL… op… er" → "de-VEL-op-er" → "I'm a developer."

## Chapter Test Answers

### Part A

1. reproduce
2. flaky
3. root cause
4. regression
5. workaround
6. throughput (how many requests per second)
7. latency (how long a request takes)
8. inference (using the trained model, not training it)
9. embeddings
10. hallucination

The extra words are *nit* and *blocker*.

### Part B

11. b — a question with a reason, about the code.
12. a — early, honest, and with a plan.
13. b — "doubt" can sound like disbelief internationally; also more specific.
14. b — puts the responsibility on the speaker.
15. b — specific and verifiable; (a) overclaims.
16. b — gives a result, not just activity.

### Part C (2 marks each: 1 for the main correction, 1 for a fully natural sentence)

17. I'm Neha, and I've been working as a QA engineer since 2022.
18. Could you share some feedback on the data?
19. Yesterday I opened the PR.
20. The app crashes on Android. / The app is crashing on Android.
21. The request goes to Redis first.
22. I've been getting the error since this morning. / The error has been appearing since this morning.

### Part D (3 marks each: 1 for content, 1 for structure, 1 for natural, polite language)

23. Model: "I'm blocked on AWS credentials. I asked in the IT channel yesterday, but I haven't had a reply yet. Dev, could you help me get them today? I can't deploy to the test environment without them."
24. Model: "blocking: Could we move the API key out of the code and into our secrets manager? If it's committed to Git, anyone with repo access can see it, and we'd have to rotate it."
25. Model: "A cache is like keeping the chai masala next to the stove instead of in the storeroom. We keep the information people ask for most often close at hand, so the app can show it faster."
26. Model: "When the model marks a ticket as urgent, it's right 75 percent of the time — that's the precision, 30 out of 40. But it finds only half of the urgent tickets — the recall is 50 percent, 30 out of 60." (Common mistake: swapping the two. Precision uses the 40 flagged tickets; recall uses the 60 real urgent tickets.)

### Part E

27. b — KASH /kæʃ/
28. The second syllable: de-VEL-op-er /dɪˈvɛləpər/
29. Q — /kjuː/
30. up-DATE — it's a verb here. (The noun is UP-date.)

**Scoring:** 38–44: excellent, move on. 31–37: pass; review the sections where you lost marks. Below 31: repeat sections 21.5–21.9 and Exercises 21.3 and 21.10, then retake the test in three days.
