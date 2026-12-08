# Chapter 21 — Practice and Chapter Test


<div class="callout callout-note">

**Note:** Answers are on the next page, [Chapter 21 — Answers](answers.md). Write your answers in a notebook first, then check.

</div>


## Practice Exercises

### Exercise 21.2 — Make Code Review Comments Collaborative (Medium)

Rewrite each comment so that it is polite, clear and collaborative. Use a question or suggestion, a reason, and a label (*nit:*, *suggestion:*, *question:*, *blocking:*) where useful.

1. Rename this variable.
2. This function is too long.
3. Why are you not using the existing date helper?
4. Wrong. This will break for empty input.
5. Add a test.
6. Don't use print. Use the logger.
7. This query is slow.
8. Remove this commented-out code.
9. You forgot error handling for the API call.
10. Good. (The author split a 200-line function into three small, well-named functions. Write specific praise.)

### Exercise 21.3 — Use the Blocker Formula (Medium)

Turn each set of notes into a clear spoken blocker using the formula "I'm blocked on X. I've tried Y. Could you Z?" Add a name or a time where it helps.

1. VPN access / restarted laptop, reinstalled the VPN client / Dev (IT) to check my account.
2. Client's test data / emailed their team twice / Priya to mention it on today's client call.
3. CI pipeline fails at the Docker build step / cleared the cache, re-ran twice / Karan to check the Dockerfile change he made yesterday.
4. Designs for the error states / checked Figma, nothing there / Krupa to share them by Wednesday.
5. GPU quota on AWS / requested an increase on Monday / manager to approve the request.
6. Unclear requirement for the export format / read the ticket, asked in the channel / Sameer for a 10-minute call.
7. Vendor sandbox rate limit / reduced test requests, added delays / Rohan to ask the vendor for a higher limit.
8. Staging database password expired / tried the reset link, got an error / infra team to reset it.

### Exercise 21.4 — Order the Architecture Walk-through (Medium)

These ten sentences describe how a document-upload feature works, but they are mixed up. Write the letters in the correct order. Then underline every sequence or connecting word (*first, then, which, if, otherwise, once, after that, finally, meanwhile*).

- A. A worker picks up the job from the queue and runs OCR on the file.
- B. Otherwise, the API stores the file in S3 and creates a record in PostgreSQL with the status "pending".
- C. Finally, the worker updates the status in PostgreSQL to "ready".
- D. First, the user selects a PDF in the React app and clicks "Upload".
- E. Meanwhile, the app checks the status every few seconds and shows "Ready" when the job is done.
- F. If the file is too large, the API returns a 413 error, and the app shows a message.
- G. After that, the worker saves the embeddings in the vector database.
- H. The app sends the file to our upload API, which checks the file type and size.
- I. Then the API pushes a job onto the queue and immediately returns a job ID to the app.
- J. Once the text is extracted, the worker splits it into chunks and generates embeddings.

### Exercise 21.5 — Choose and Explain (Challenging)

Choose the correct term in brackets and explain your choice in one short sentence.

1. One user's page takes four seconds to load. This is a (latency / throughput) problem.
2. During the sale, the system can process only 50 orders per second, but we need 200. This is a (latency / throughput) problem.
3. A test passes on your laptop, fails on CI, and passes when re-run with no changes. It is (flaky / a regression).
4. The export worked last month, but it fails after Monday's release. It is (flaky / a regression).
5. "Until we fix it, users can download the report from the old page." This describes a (root cause / workaround).
6. The model marked 50 emails as spam, and 45 of them really were spam. This number tells you about (precision / recall).
7. There were 100 spam emails in total, and the model caught 45 of them. This tells you about (precision / recall).
8. Using a trained model to answer a customer's question in production is (training / inference).
9. The chatbot confidently described a refund policy that does not exist. This is (a hallucination / overfitting).
10. Turning each paragraph into a list of numbers so we can search by meaning means creating (embeddings / tokens).
11. A review comment about SQL built by joining user input into a string should be labelled (nit: / blocking:).
12. A review comment about an extra space before a bracket should be labelled (nit: / blocking:).

### Exercise 21.6 — Stand-up Builder (Challenging)

Turn each set of notes into a natural stand-up update of 30–45 seconds. Write it first, then say it aloud.

1. Yesterday: finished login API, opened PR. Today: review comments, then start password reset. Blockers: none.
2. Yesterday: tested search on iOS, logged 2 bugs. Today: retest fixes, run regression suite. Blocker: no iPad available for testing.
3. Yesterday: ran eval on the new prompt — accuracy up, cost up about 20 percent. Today: try a shorter prompt. Blockers: none.
4. Yesterday: most of the day in client workshop; little progress on ticket. Today: back on CSV import.
5. Yesterday: migration script — slower than expected, many empty values. Today: continue; new estimate Thursday. Blocker: need decision on empty values from Sameer.
6. Yesterday: on call; one alert at night, log server disk full, cleaned old logs. Today: ticket to add a disk-space alert.
7. Yesterday: paired with Neha on her Docker problem, fixed. Today: own ticket (notifications). Reminder: on leave tomorrow.
8. Yesterday: still no API keys from client, so built mocks instead. Today: continue with mocks. Blocker: keys — need Priya to chase the client.

### Exercise 21.7 — Explain It Without Jargon (Challenging)

Rewrite each sentence for a non-technical colleague (an account manager, HR, or a client's business owner). Start with what it means for them. Use an analogy if it helps.

1. We added a Redis cache in front of Postgres, so p95 latency dropped from 2 seconds to 300 ms.
2. The deploy failed because of a misconfigured environment variable in the Helm chart.
3. We need to refactor the billing module to pay down technical debt before adding new features.
4. The LLM hallucinated because retrieval returned irrelevant chunks.
5. The vendor's API rate-limits us to 100 requests per minute.
6. There was a race condition in the inventory service, so we oversold some items.
7. We're migrating from a monolith to microservices.
8. The fraud model has high precision but low recall.

## Translation Practice

### Exercise 21.8 — Gujarati to English (Medium)

Translate into natural workplace English. Think in chunks from this chapter; do not translate word by word.

1. હું payments team માં backend developer છું.
2. આ bug staging પર reproduce થાય છે, પણ local પર નથી થતો.
3. મૂળ કારણ timezone નું ખોટું conversion હતું.
4. Fix deploy ન થાય ત્યાં સુધી કામચલાઉ ઉપાય તરીકે users page refresh કરી શકે છે.
5. મારું કામ staging database ના access ને લીધે અટકેલું છે.
6. મેં password reset કરી જોયો, પણ હજુ પણ error આવે છે.
7. તમે મને staging database નો access આપી શકશો?
8. મને નથી લાગતું કે હું શુક્રવાર સુધીમાં આખું feature પૂરું કરી શકીશ.
9. "Real-time" થી તમારો અર્થ શું છે — એક સેકન્ડમાં કે થોડી મિનિટોમાં?
10. મેં બરાબર સમજ્યું છે કે નહીં તેની ખાતરી કરવા માંગું છું: તમારે export માં cancelled orders પણ જોઈએ છે, બરાબર?
11. સારું પકડ્યું, આભાર! મેં છેલ્લા commit માં સુધારી દીધું છે.
12. શું આપણે આ function ને બે નાના functions માં વહેંચી શકીએ?
13. મોટું model વધુ સારા જવાબ આપે છે, પણ તે ધીમું અને મોંઘું છે.
14. આ વિશે આપણે stand-up પછી વાત કરીએ?

### Exercise 21.9 — English to Gujarati (Easy)

Translate into natural, everyday Gujarati. You may keep common technical words (test, deployment, model, client) in English, as people do in Ahmedabad offices.

1. About half of the migration is done.
2. The test is flaky; it fails about once in five runs.
3. Latency went up after yesterday's deployment.
4. Could you give me an example?
5. I want to flag a risk: the client's data has more edge cases than we expected.
6. The model reads our documents before answering, like an open-book exam.
7. I still have some concerns, but I'm happy to go with this decision.
8. Is my explanation clear?

## Sentence Correction

### Exercise 21.10 — Correct the Workplace Sentences (Medium)

Each sentence has one or more mistakes, or is unclear for international colleagues. Rewrite it correctly and naturally.

1. Myself Karan, I am working in backend team since three years.
2. Yesterday I have fixed the login bug.
3. Please give me a feedback on my PR.
4. The datas are stored in S3.
5. I have one doubt regarding the API.
6. The app is getting crashed when user uploads big file.
7. Request is first going to gateway and gateway is sending to service.
8. I am not able to reproduce it since morning.
9. We did the training of model on 5,000 examples.
10. Kindly do the needful and approve my PR ASAP.
11. The error is coming again after the release.
12. Today I will be doing the testing of export API.
13. I wrote many codes for this feature.
14. The model is giving hallucination for pricing questions.
15. Did you understood my explanation?
16. I am agree with Rohan's approach.

## Speaking Activities

Do every activity **aloud**. Record yourself on your phone where the task says so (Chapter 20.8). Listen once for content and once for clarity.

### Exercise 21.11 — Your 15-Second and 60-Second Introductions (Easy)

1. Write keywords (not full sentences) for your role, team, main work, current focus and one achievement.
2. Say your 15-second introduction five times. Then record it.
3. Say your 60-second introduction three times. Then record it, timing yourself.
4. Listen back and use the checklist below. Record once more.

**Success checklist:**

- I started with my name and role — not "Myself…" or my education history.
- I used the present simple for regular work ("I build", "I test").
- I mentioned the team or product.
- The 60-second version included a current project and one concrete result.
- I spoke at a calm pace, with pauses between ideas.
- The 15-second version was between 10 and 20 seconds; the 60-second version was between 45 and 75 seconds.

### Exercise 21.12 — Architecture Walk-through Aloud (Medium)

1. Choose a system you know from work. If you can't discuss work systems, use the document-upload feature from Exercise 21.4 or the RAG pipeline in section 21.3.
2. Draw a simple diagram on paper: boxes and arrows, maximum eight boxes.
3. Explain it aloud in about two minutes, pointing to each box as you speak. Start with "Let me start with the big picture…"
4. Record it. Listen and count your sequence words.

**Success checklist:**

- I started with a one-sentence overview.
- I followed one request from start to finish.
- I used at least five connecting words (*first, then, which, if, once, after that, finally*).
- I used the present simple for how the system works.
- I described at least one design choice with "because" or "so that".
- I checked understanding at least once ("Does that make sense so far?").

### Exercise 21.13 — A Week of Stand-ups (Medium)

1. Say aloud each of the eight stand-ups you wrote in Exercise 21.6, without reading. Look at your keywords only.
2. Time each one. Aim for 30–45 seconds.
3. For the next five working days, prepare your real stand-up with three keywords per part, and say it aloud once at your desk before the meeting.
4. After each real stand-up, write one sentence in your notebook: "Today I said… Next time I'll say…"

**Success checklist:**

- I gave results, not only activities ("I've finished…", "It's in review").
- I used the simple past for yesterday and "I'll / I'm going to" for today.
- I mentioned blockers clearly, with a request if needed.
- I stayed under 60 seconds.
- I did not read full sentences from my notes.

### Exercise 21.14 — Role-play: Disagree, Decide, Explain (Challenging)

Do this with a colleague, a friend, or alone (play both roles, changing your chair for each role).

**Part 1 (3 minutes):** Your tech lead proposes rewriting the whole frontend in a new framework before a major client release. You think it's too risky right now. Disagree politely, give two reasons, and propose an alternative. Reach a decision.

**Part 2 (1 minute):** Now explain the decision to a non-technical account manager who asks, "So will the client get the new features on time?" Use one analogy.

**Success checklist:**

- I acknowledged the other view before disagreeing ("I see the benefit, but…").
- I gave at least two specific reasons.
- I proposed a practical alternative.
- I used a phrase to reach a decision ("So it sounds like we're going with…").
- In Part 2, I started with the impact for the client and used no unexplained jargon.
- My voice stayed calm and friendly throughout.

### Exercise 21.15 — Tech Pronunciation Drill (Easy)

1. Read the "Everyday tech words" and "Tools, products and platforms" tables in section 21.13 aloud: each word three times.
2. Say these ten sentences aloud, stressing the capitalised syllables:
    1. Let's clear the CACHE and try again.
    2. The job is still in the QUEUE.
    3. We deploy everything on koo-ber-NET-eez.
    4. The service runs behind EN-jin EKS.
    5. I'm a de-VEL-op-er on the data team.
    6. Can you share your a-NAL-y-sis by Friday?
    7. The SKEE-muh change needs a migration.
    8. I'll up-DATE the ticket after the call.
    9. The THROO-put dropped during the sale.
    10. We moved the data from my-ess-kyoo-EL to POHST-gres.
3. Record the ten sentences. Listen and mark any word that sounded unclear. Practise those five more times.

**Success checklist:**

- cache sounded like "cash"; queue sounded like the letter Q.
- I stressed the correct syllable in developer, analysis, update (verb) and Kubernetes.
- I used /v/ in *version* and *server*, /w/ in *workflow*, and a "th" sound in *throughput*.
- I did not add an extra vowel at the end of words like *tests* and *scripts*.

## Chapter Test

Total: **44 marks**. Pass mark: **31 marks** (about 70 percent). Time: 40 minutes. Do Part D in writing, then say each answer aloud.

### Part A — Vocabulary (10 marks, 1 mark each)

Fill each blank with one word or phrase from the box. Two words are extra.

Box: *root cause, workaround, regression, flaky, reproduce, latency, throughput, inference, embeddings, hallucination, nit, blocker*

1. I can't <span class="blank"></span> the bug on my laptop; it only happens on staging.
2. This test is <span class="blank"></span> — it fails randomly, even with no code changes.
3. The <span class="blank"></span> was a missing database index.
4. The export broke after the release, so it's a <span class="blank"></span>.
5. As a <span class="blank"></span>, please use the old export page for now.
6. The service can handle a <span class="blank"></span> of about 5,000 requests per second.
7. The p95 <span class="blank"></span> went up to 900 milliseconds after the deployment.
8. Our <span class="blank"></span> costs are high because every user question calls the large model.
9. We store the <span class="blank"></span> of each chunk in the vector database.
10. The model invented a product feature that doesn't exist — a clear <span class="blank"></span>.

### Part B — Choose the More Professional Option (6 marks, 1 mark each)

Write *a* or *b*.

11. Code review: (a) "This is wrong, change it." (b) "I think this might miss the empty-list case — could we add a check?"
12. Deadline risk on Wednesday: (a) "Just a heads-up: I don't think I can finish everything by Friday. I can deliver the API by Friday and the UI by Tuesday." (b) "It's almost done." (when it isn't)
13. Clarifying: (a) "I have a doubt." (b) "I have a question about the export format."
14. To a client: (a) "Did you understand?" (b) "Am I explaining this clearly?"
15. Reporting AI results: (a) "The model is 100% accurate." (b) "On our test set of 200 questions, it answered 184 correctly."
16. Stand-up: (a) "Yesterday I was working on many things." (b) "Yesterday I finished the refund API; it's in review now."

### Part C — Correct the Sentence (12 marks, 2 marks each)

17. Myself Neha and I am working as QA since 2022.
18. Please share a feedback on the datas.
19. Yesterday I have opened the PR.
20. The app is getting crashed on Android.
21. Request is going to Redis first.
22. The error is coming since morning.

### Part D — Short Production (12 marks, 3 marks each)

23. Write a spoken blocker update: you're blocked on AWS credentials; you asked in the IT channel yesterday; you need Dev's help today.
24. Rewrite as a collaborative review comment: "Don't put the API key in the code."
25. Explain a cache to a non-technical colleague in one or two sentences, using an analogy.
26. The model flagged 40 tickets as urgent; 30 of them really were urgent. There were 60 urgent tickets in total. Write one or two accurate sentences giving the precision and the recall.

### Part E — Pronunciation (4 marks, 1 mark each)

27. "Cache" sounds like: (a) KAYSH (b) KASH (c) ka-SHAY
28. Which syllable is stressed in "developer"?
29. "Queue" sounds the same as which letter of the alphabet?
30. In "I'll update the ticket", is it UP-date or up-DATE?
