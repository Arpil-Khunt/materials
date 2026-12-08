# Chapter 21: English for Software and AI Professionals

## Learning Objectives

By the end of this chapter, you will be able to:

- Explain what you do at work in 15 seconds and in 60 seconds, without sounding nervous or reading from a script.
- Describe a project clearly using the pattern **problem → solution → impact**, and make your own contribution clear.
- Walk someone through a system's architecture in a logical order ("The request first hits the API gateway, which…").
- Talk naturally about APIs, endpoints, databases, latency and throughput, using the right verbs and prepositions.
- Report bugs and debugging work with precise words: reproduce, root cause, workaround, regression, flaky test.
- Ask for clarification politely and confirm your understanding before you start work.
- Report progress, blockers and deadline risks honestly, early, and with a plan.
- Give a short, clear stand-up update every day.
- Write and respond to code review comments in a collaborative, respectful way.
- Join technical discussions, give your opinion, and disagree without sounding rude.
- Explain technical ideas to non-technical colleagues using simple analogies.
- Discuss AI and machine learning work (training, inference, embeddings, evaluation, precision and recall) clearly and carefully.
- Pronounce common technical words clearly, with the right stress.

## Why This Matters

You already know your technical work. You can debug a Python stack trace, write a SQL query, or set up a Docker container. The problem is often not knowledge — it is **expressing** that knowledge in English, in real time, in front of people. In a stand-up, in a code review, or on a call with a client in London or Texas, the person who explains clearly is the person who is trusted.

Here is the good news: workplace technical English is a **small, repeated language**. The same 200–300 phrases appear again and again: "I'm blocked on…", "It turned out that…", "Could we…?", "Just to make sure I understand…". If you learn these phrases as **chunks** (Chapter 17.2) and say them aloud every day, you will sound clear and confident much faster than you expect.

This chapter gives you those chunks, with realistic examples from an Ahmedabad software company working with US and UK clients.


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** તમારું technical knowledge પહેલેથી સારું છે. આ chapter નો હેતુ નવું technology શીખવવાનો નથી, પણ જે તમે જાણો છો તે અંગ્રેજીમાં સ્પષ્ટ અને આત્મવિશ્વાસથી કહેતાં શીખવવાનો છે. Office માં વપરાતા વાક્યો મોટા ભાગે એ જ હોય છે — એટલે તેમને "તૈયાર ટુકડા" (chunks) તરીકે યાદ રાખો અને રોજ મોટેથી બોલો.

</div>


## Before You Begin

This chapter uses ideas from earlier chapters. You do not need to master them first, but a quick look will help:

- **Present perfect** for results ("I've fixed the bug", "We've deployed it") — Chapter 5.4.
- **Polite questions** ("Could you…?", "Would it be possible to…?") — Chapter 6.9.
- **Agreeing and disagreeing politely** — Chapter 13.6; **clarifying** — Chapter 13.7.
- **Thinking in chunks** instead of translating word by word — Chapter 17.2.
- **Word stress** — Chapter 18.7. You will need it in section 21.13.
- **Self-recording** — Chapter 20.8. Many speaking tasks here ask you to record yourself.

**How to study this chapter (2 hours a day):** This chapter is long. Do not try to finish it in one day. A good plan:

1. Day 1: sections 21.1–21.4, plus Exercise 21.1.
2. Day 2: sections 21.5–21.8, plus Exercises 21.3 and 21.6, and Speaking Activity 21.13.
3. Day 3: sections 21.9–21.11, plus Exercises 21.2, 21.4 and 21.7.
4. Day 4: sections 21.12–21.13, plus Exercise 21.5, the translation and correction exercises, and the remaining speaking tasks.
5. Day 5: Chapter Test, then review your weakest section.

**Quick self-check before you start.** Say these aloud. If any feel difficult, that section is your focus.

- "I'm a backend developer on the payments team."
- "I'm blocked on the staging database. I've tried resetting my credentials. Could you check my access?"
- "Good catch — thanks. I've fixed it in the latest commit."

## 21.1 Explaining What You Do

People will ask you "What do you do?" or "What's your role?" at the start of meetings, on client calls, at conferences, and in interviews. A clear answer creates a strong first impression.

### The basic formula

Use this order. It works for any role.

| Part | Question it answers | Example |
|---|---|---|
| Role | What are you? | I'm a backend developer… |
| Team or product | Where do you fit? | …on the payments team at Finlytics. |
| Main work | What do you do every day? | I mainly build and maintain our APIs. |
| Detail (optional) | With what? For whom? | We use Python, FastAPI and PostgreSQL. |
| Current focus (optional) | What now? | Right now I'm working on refunds. |

### Useful chunks

- I'm a / I work as a **frontend developer**.
- I'm on the **data platform** team. / I'm part of the **mobile** team.
- I'm responsible for **the search service**.
- I mainly work on **our internal tools**.
- Most of my time goes into **writing and reviewing code**.
- I look after **our CI/CD pipelines**. (look after = take care of)
- Right now I'm working on **a new onboarding flow**.
- I work closely with **the product and design teams**.

### The 15-second version

This is for quick introductions: the start of a meeting, a new client call, a team lunch.

1. "Hi, I'm Neha. I'm a QA engineer on the mobile team. I mainly write automated tests for our Android and iOS apps."
2. "Hi everyone, I'm Karan. I'm a backend developer — I work on the payments service, mostly in Python and FastAPI."
3. "I'm Meera, a data scientist. I build and evaluate the models behind our recommendation feature."
4. "I'm Dev. I'm on the DevOps team, so I look after our AWS infrastructure and our Kubernetes clusters."
5. "Hi, I'm Krupa. I'm a frontend developer. I work on the customer dashboard in React."
6. "I'm Rohan, an ML engineer. I work on our LLM-based support assistant — mainly the retrieval and evaluation parts."


<div class="callout callout-speak">

**Speak Aloud:** Read each 15-second introduction aloud three times. Then replace the name, role and work with your own details and say it five times. Aim for one smooth breath per sentence.

</div>


### The 60-second version

This is for interviews, new team members who want to know more, or a client who asks "Tell me a bit about your work." Add context, a current project, and one thing you are proud of.

**Model (backend engineer, product company):**

"Hi, I'm Parth. I'm a backend engineer at a product company here in Ahmedabad. We build a customer-support platform for online shops, and most of our customers are in the US and the UK. I'm on the platform team, and I mainly work with Python, FastAPI and PostgreSQL. Most of my time goes into building and maintaining our APIs — for example, the ticketing service and our integrations with other tools. For the last few months, I've also been working on our AI assistant, which suggests replies to support agents. My part is the retrieval layer: making sure the model gets the right help-centre articles before it writes an answer. What I enjoy most is making slow things fast — last quarter, our team brought search response time down from about two seconds to under half a second."

**Model (QA engineer, service company):**

"I'm Hetal, and I'm a senior QA engineer at a service company in Prahladnagar. I'm currently working on a project for a healthcare client in the UK — it's an appointment-booking web app. I lead the testing for the patient side of the app. That means I plan the test cases for each release, write automated tests with Playwright, and work with the developers when we find bugs. I also do the final check before every release goes to production. Recently I set up visual regression tests, so now we catch layout problems before the client does. I like my role because I get to see the whole product, not just one part."

**Why these work:**

- They start with the role, not with personal history ("I was born in…", "I completed my schooling from…").
- They use present simple for regular work ("I build", "I lead") and present perfect continuous for recent ongoing work ("I've been working on").
- They end with one concrete achievement, said modestly ("our team brought…").


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** "તમે શું કરો છો?" પ્રશ્નનો જવાબ તમારી role થી શરૂ કરો — તમારો આખો life history નહીં. ક્રમ યાદ રાખો: Role → Team/Product → રોજનું કામ → હાલનું કામ → એક નાની સિદ્ધિ. રોજના કામ માટે simple present ("I build", "I test") વાપરો, "I am building" નહીં.

</div>


### Explaining your work to family and non-technical people

Your relatives at a Navratri gathering will not understand "I maintain microservices on Kubernetes." Use simple words and what the product does for people:

- "I work for a company that makes software for hospitals. My job is to make sure the app doesn't have mistakes before patients use it."
- "I write the part of an app that people don't see — the part that stores information and sends it to the screen."
- "We make a computer program that answers customer questions automatically, a bit like a smart helper."


<div class="callout callout-mistake">

**Common Mistake:** <span class="lbl-wrong">Wrong:</span> *I am working as a developer since two years.* <span class="lbl-right">Right:</span> *I've been working as a developer for two years.* / *I've worked as a developer for two years.* Gujarati says "બે વર્ષથી" with a present verb, but English needs the present perfect with **for** + a period of time (Chapter 5.5, Chapter 10.8).

</div>



<div class="callout callout-mistake">

**Common Mistake:** <span class="lbl-wrong">Wrong:</span> *My work is to do coding.* <span class="lbl-right">Right:</span> *I write code for…* / *I build…* Name the real action. "Coding" alone says very little; "I build the APIs for our mobile app" says a lot.

</div>


## 21.2 Describing a Project

When someone asks "What are you working on?" or "Tell me about a project you're proud of", use this structure: **problem → solution → impact**. Add **your role** so the listener knows what *you* did.

### The structure

| Step | What to say | Useful chunks |
|---|---|---|
| Context | Who it was for and why | We were working with a logistics client in the UK… |
| Problem | What was wrong or needed | The main problem was that… / Users were struggling to… |
| Solution | What the team built | So we built… / We decided to… / The idea was to… |
| My role | Your part | I was responsible for… / My part was… / I personally… |
| Impact | What changed (with numbers if you have them) | As a result… / This reduced… / Now the team can… |

### Tenses that fit each step

- **Simple past** for the story: "We built", "The client asked", "I designed".
- **Present simple** for how the system works now: "When an agent opens a ticket, the system searches…"
- **Present perfect** for results up to now: "It has cut handling time by about a quarter."

### Model 1: An LLM-based support assistant (product company)

"Our support agents were spending a lot of time searching through hundreds of help-centre articles to answer customer questions. So we built an internal assistant that uses retrieval-augmented generation, or RAG. When an agent opens a ticket, the system searches our articles, picks the three most relevant ones, and asks the model to draft a reply based only on those articles. The agent always reviews and edits the draft before sending it. I built the retrieval pipeline — splitting the articles into chunks, creating the embeddings, and storing them in PostgreSQL with pgvector. I also set up the evaluation, so we could measure answer quality before each release. After two months, average handling time per ticket dropped by roughly a quarter, and agents now accept most drafts with only small edits."

### Model 2: Invoice processing (service company, US client)

"The client is a mid-sized accounting firm in Chicago. Their team was typing data from scanned invoices into their system by hand, which was slow and error-prone. We built a pipeline that reads each invoice with OCR, pulls out fields like the vendor name, date and total, and sends anything uncertain to a human for review. I worked on the backend — the FastAPI service and the queue that handles the uploads. The hardest part was handling very different invoice formats. Now about eight out of ten invoices go through without any manual typing, and the client's team spends their time checking, not typing."

### Model 3: A performance fix (short version for a stand-up or a quick chat)

"Our dashboard was taking about eight seconds to load for big customers. I found that we were running a separate query for every row — the classic N+1 problem. I rewrote it as a single query with a join and added an index. Now it loads in under two seconds."

### "We" or "I"?

In Indian workplaces, people often say "we" for everything to sound humble. That is kind, but in interviews and performance reviews, the listener needs to know **your** part. Use "we" for the team's work and "I" for your own work:

- "**We** built a new search feature. **I** designed the indexing and wrote most of the backend."
- "**The team** migrated to Kubernetes. **My part** was moving the three payment services and writing the runbooks."

### Talking about impact honestly

Use real numbers if you have them. If you are not sure, use honest approximation words: *roughly*, *about*, *around*, *nearly*, *more than*, *from … to …*.

- "It cut the build time from about 20 minutes to around 7."
- "Error rates dropped noticeably — I don't have the exact number, but it went from several alerts a day to almost none."
- "It saved the support team roughly a day of work each week."


<div class="callout callout-pro">

**Professional Tip:** If you don't have a number, describe the change in behaviour: "Before, the client emailed us every week about slow pages. Since the fix, we haven't had a single complaint." This is honest and convincing.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Project વિશે વાત કરતી વખતે ક્રમ: સમસ્યા શું હતી → અમે શું બનાવ્યું → મારો ભાગ શું હતો → તેનાથી શું ફાયદો થયો. Team ના કામ માટે "we" અને તમારા પોતાના કામ માટે "I" વાપરો — એમાં ઘમંડ નથી, એ સ્પષ્ટતા છે. આંકડા ન હોય તો ખોટા આંકડા ન બનાવો; "roughly", "about" જેવા શબ્દો વાપરો.

</div>


## 21.3 Describing Architecture

Explaining architecture is like giving directions in Ahmedabad: start from a place the listener knows, then go step by step, and say where each road leads. The secret is **sequence words** and **relative clauses** (Chapter 9.6) that connect one component to the next.

### Start at a high level, then zoom in

- "Let me start with the big picture, and then I'll go into the details."
- "At a high level, there are three parts: the frontend, the API layer and the data layer."
- "I'll follow one request from start to finish."
- "Let me share my screen and draw it — that'll be easier."

### Following a request: sequence chunks

| Function | Chunks |
|---|---|
| First step | The request first hits… / It all starts when… |
| Next step | From there, … / Then… / After that, … / Next, … |
| Connecting with "which" | …the API gateway, which routes it to… |
| Condition | If it's a cache hit, … / If the call fails, we retry… |
| Fallback | If not, we fall back to… / Otherwise, … |
| Time | Once the job is done, … / As soon as the file is uploaded, … |
| In parallel | At the same time, … / In parallel, … / Meanwhile, … |
| Last step | Finally, … / At the end, the response goes back to… |

### Model walk-through: an e-commerce search feature

Read this aloud slowly. Notice the sequence words in bold.

"Let me start at a high level and then go into the details. Users interact with a React app. When a user searches for a product, the request **first** hits our API gateway, **which** checks the auth token and routes the request to the search service. The search service is a FastAPI app running on Kubernetes — we usually have four to six pods, and they scale up automatically when traffic increases.

The service **first** checks Redis to see if we've seen the same query recently. **If** it's a cache hit, we return the result straight away — that takes around 20 milliseconds. **If** it's a miss, we query PostgreSQL, store the result in Redis with a ten-minute expiry, and **then** return it.

Anything slow — like generating reports or sending emails — doesn't happen inside the request. **Instead**, we push a job onto a queue, and a separate worker picks it up and processes it in the background. **Finally**, all the logs and metrics go to Grafana, so we can see latency and error rates in one place.

Does that make sense so far? I'm happy to zoom in on any part."

### Model walk-through: a RAG pipeline

"There are two flows: ingestion and query. **In the ingestion flow**, every night a job pulls new documents from Confluence and Google Drive. It splits each document into chunks of about 500 tokens, creates an embedding for each chunk, and stores the chunks and embeddings in a vector database.

**In the query flow**, when a user asks a question, we **first** create an embedding for the question. **Then** we search the vector database for the most similar chunks — usually the top five. **After that**, we send those chunks, together with the question and our instructions, to the LLM. The model writes an answer and includes the sources. **Before** the answer goes back to the user, a small check makes sure every source in the answer actually exists in the retrieved chunks. **If** the check fails, we show a safe fallback message instead."

### Describing components: what each part "does"

Use simple present verbs: *handles, stores, routes, checks, sends, receives, caches, processes, exposes, calls, triggers, scales*.

| Component | Sentence |
|---|---|
| Load balancer | The load balancer spreads incoming traffic across the pods. |
| API gateway | The gateway handles authentication and rate limiting. |
| Service | The order service exposes a REST API for the mobile app. |
| Cache | Redis caches the results of expensive queries. |
| Database | PostgreSQL stores all the user and order data. |
| Queue | The queue holds jobs until a worker is free. |
| Worker | The worker processes uploads in the background. |
| Object storage | Uploaded files are stored in S3. |
| CDN | The CDN serves images and static files from a location close to the user. |
| Monitoring | Prometheus collects metrics, and Grafana shows them on dashboards. |

### Talking about design choices

- "We chose PostgreSQL **because** our data is very relational."
- "We put a cache in front of the database **to** reduce load during peak hours."
- "We moved email sending to a background worker **so that** the API responds faster."
- "**The downside is that** we now have to think about cache invalidation."
- "**At the moment** it's a monolith, but **we're planning to** split out the billing part."


<div class="callout callout-tip">

**Tip:** When you explain architecture on a call, pause after each major part and check: "Is that clear so far?" or "Any questions before I go on?" Short pauses give the listener time to build the picture in their head — and they give you time to breathe.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Architecture સમજાવતી વખતે એક request ને શરૂઆતથી અંત સુધી "follow" કરો: પહેલાં ક્યાં જાય છે, પછી ક્યાં, શરત (if) હોય તો શું થાય. "which" વાપરીને બે components જોડો: "The request hits the gateway, which sends it to the service." દરેક component માટે simple present વાપરો: stores, handles, sends.

</div>



<div class="callout callout-mistake">

**Common Mistake:** <span class="lbl-wrong">Wrong:</span> *Request is going to gateway and gateway is sending to service.* <span class="lbl-right">Right:</span> *The request goes to the gateway, which sends it to the service.* For how a system normally works, use the **present simple**, not the present continuous, and remember **the** before specific components.

</div>


## 21.4 Talking About APIs, Databases, and Data

Technical English has fixed verb + noun pairs (collocations, Chapter 14.6). Using the right pair makes you sound fluent immediately.

### APIs and endpoints

| Natural phrase | Example |
|---|---|
| call an API / make an API call | The app calls the payments API when the user clicks "Pay". |
| hit an endpoint | We hit the /orders endpoint about 2,000 times a minute. |
| send a request | The frontend sends a POST request with the form data. |
| return a response / return an error | The endpoint returns a 404 if the order doesn't exist. |
| expose an endpoint | The user service exposes a /profile endpoint. |
| deprecate an endpoint | We're deprecating version 1 of the API next quarter. |
| rate-limit | We rate-limit each client to 100 requests per minute. |
| time out | The call to the shipping API times out after 30 seconds. |
| pass a parameter | You need to pass the customer ID as a query parameter. |
| paginate the results | The list endpoint paginates the results — 50 per page. |

**Saying status codes:** "It returns a four-oh-four" (404) or "a four hundred and four" in some places; most developers say "**four-oh-four**", "**five hundred**" (500), "**two hundred**" (200), "**a four-oh-one**" (401). You can also add the name: "a 401 Unauthorized", "a 503 Service Unavailable".

### Databases

| Natural phrase | Example |
|---|---|
| query a table / run a query | I ran a query on the orders table. |
| store data in | We store sessions in Redis. |
| write to / read from | The service writes to the primary and reads from a replica. |
| add an index on a column | Adding an index on user_id made the query much faster. |
| run a migration | We'll run the migration during the maintenance window. |
| back up / restore | The database is backed up every six hours. |
| join two tables | We join the orders and customers tables on customer_id. |
| a slow query / a long-running query | A long-running query was locking the table. |

### Latency and throughput

These two words are often confused.

- **Latency** = how long **one** request takes. "The p95 latency is about 300 milliseconds." (Say: "P ninety-five latency".)
- **Throughput** = how **many** requests (or jobs) the system handles in a period of time. "The service can handle around 5,000 requests per second."

An analogy: on the Ahmedabad BRTS, latency is how long **your** trip from Maninagar to Navrangpura takes; throughput is how many **passengers** the whole route carries in an hour. A system can have good throughput but bad latency, and the other way round.

More useful phrases:

- "Latency **went up** after the deployment." / "Latency **spiked** around 7 p.m."
- "We **reduced** latency by caching the results." / "We **brought** latency **down** to under 200 milliseconds."
- "The bottleneck is the database, not the API." (bottleneck = the slowest part that limits everything)
- "We need to **scale** the workers to increase throughput."
- "Our uptime last month was 99.9 percent." (Say: "ninety-nine point nine percent".)

### Saying numbers and units aloud

| Written | Say |
|---|---|
| 250 ms | two hundred and fifty milliseconds |
| 1.5 GB | one point five gigabytes |
| 10k req/s | ten thousand requests per second |
| 3x faster | three times faster |
| v2.3.1 | version two point three point one |
| 99.95% | ninety-nine point nine five percent |
| 0.8 | zero point eight / point eight |

### "Data": singular or plural?

In everyday workplace English, **data** is usually treated as uncountable, like *water* or *information*: "The data **is** in the S3 bucket." "We don't have **much** data for that region." In academic writing, you will also see "the data **are**". Both are acceptable; at work, "the data is" is more common. Never say "datas".

Similar uncountable words at work: *information, feedback, advice, software, hardware, equipment, code, documentation*. So: "some feedback" (not "a feedback"), "a piece of advice", "the code is", "a lot of documentation".


<div class="callout callout-mistake">

**Common Mistake:** <span class="lbl-wrong">Wrong:</span> *Please give me a feedback on my code.* <span class="lbl-right">Right:</span> *Could you give me some feedback on my code?* <span class="lbl-wrong">Wrong:</span> *I wrote many codes today.* <span class="lbl-right">Right:</span> *I wrote a lot of code today.* (In English, "code" for software is uncountable.)

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Latency એટલે એક request ને કેટલો સમય લાગે; throughput એટલે એક સેકન્ડ કે મિનિટમાં કેટલી requests સંભાળી શકાય. "data", "code", "feedback", "information" અંગ્રેજીમાં સામાન્ય રીતે ગણી ન શકાય એવા (uncountable) શબ્દો છે, એટલે "datas", "codes", "a feedback" ન કહો.

</div>


**Quick Check:** try this exercise now, while sections 21.1–21.4 are fresh. The answers are in the Answer Key.

### Exercise 21.1 — Choose the Right Technical Verb (Easy)

Fill each blank with one word from the box. Use each word once. You may need to change the form (for example, add *-s* or *-ed*).

Box: *hit, times, store, returns, add, run, paginate, reduce, scale, expose*

1. The endpoint <span class="blank"></span> a 404 when the user ID is wrong.
2. We <span class="blank"></span> user sessions in Redis.
3. The mobile app <span class="blank"></span> the /login endpoint every time it starts.
4. Can you <span class="blank"></span> the migration on staging first?
5. The call to the bank API sometimes <span class="blank"></span> out after 30 seconds.
6. If we <span class="blank"></span> an index on created_at, the report query will be faster.
7. We need to <span class="blank"></span> the workers during the Diwali sale.
8. The list API should <span class="blank"></span> the results; returning 10,000 rows at once is too slow.
9. Caching helped us <span class="blank"></span> latency from 900 ms to 150 ms.
10. The new service will <span class="blank"></span> two endpoints: one for search and one for suggestions.

## 21.5 Bugs, Errors, and Debugging

Talking about bugs well is one of the most valuable skills you can have. A clear bug description saves hours. A vague one ("It's not working") wastes everyone's time.

### Core vocabulary

| Word | Meaning | Example |
|---|---|---|
| reproduce (repro) | make the bug happen again on purpose | I can reproduce it on staging, but not locally. |
| root cause | the real, underlying reason | The root cause was a missing timezone conversion. |
| workaround | a temporary way to avoid the problem | As a workaround, users can refresh the page. |
| fix / hotfix | the real solution / an urgent fix to production | We'll ship a hotfix tonight. |
| regression | something that worked before but broke after a change | This is a regression from last week's release. |
| flaky test | a test that passes sometimes and fails sometimes, with no code change | The checkout test is flaky — it fails about one run in five. |
| edge case | an unusual situation at the limits | Empty carts are an edge case we didn't handle. |
| intermittent | happening only sometimes | It's an intermittent issue; it happens a few times a day. |
| stack trace | the list of function calls shown with an error | Can you paste the full stack trace in the ticket? |
| throw / raise an exception | produce an error in code | The parser throws an exception on empty files. |
| crash | stop working suddenly | The app crashes when the camera permission is denied. |
| memory leak | memory that is used and never released | We think there's a memory leak in the image worker. |
| race condition | a bug caused by two things happening at the same time in the wrong order | Two requests updated the balance at once — a race condition. |
| roll back | go back to the previous version | We rolled back the release within ten minutes. |

### Describing a bug: the four facts

When you report a bug, aloud or in writing, give four facts: **what happens**, **when / under what conditions**, **how often**, and **impact**.

- "The app crashes **when** users upload a file larger than 10 MB. It happens **every time**. **About 3 percent of uploads** are affected."
- "Some customers see the wrong currency on the invoice page. It **only** happens for accounts created **before March**. It looks **intermittent** — maybe one in twenty page loads."
- "Login fails on Safari **after** the latest release. Chrome and Firefox are fine. **This is blocking** the client's UAT." (UAT = user acceptance testing)

For full written bug reports with steps to reproduce, expected and actual results, see Chapter 23.10.

### Telling the debugging story

When you explain what you found, people want a short story: what you checked, what you discovered, what you did. These chunks make it easy:

| Stage | Chunks |
|---|---|
| Investigating | I'm looking into it. / I'm still investigating. / I've started digging into the logs. |
| Reproducing | I was able to reproduce it locally. / I haven't been able to reproduce it yet. |
| Narrowing down | It seems to happen only when… / I've narrowed it down to the payment module. |
| Discovery | It turned out that… / The root cause was… / The problem was that… |
| Temporary action | As a workaround, … / For now, we've… |
| Fix | I've pushed a fix; it's in review. / The fix is deployed to staging. |
| Prevention | I've added a test so this doesn't happen again. |

**Model debugging update (spoken, about 40 seconds):**

"Quick update on the invoice bug. I was able to reproduce it on staging this morning. It only happens for customers whose timezone is ahead of UTC — so mostly our Australian and Indian customers. It turned out that we were converting the date twice: once in the API and once in the React app. So invoices created late at night showed the next day's date. I've removed the second conversion and added a test for timezones ahead of UTC. The fix is in review now, and if it's approved, it can go out with tomorrow's release."

### Production incidents

During an incident, keep sentences short and factual. Say what you **know**, what you **don't know yet**, and what you're **doing next**.

- "We're seeing elevated error rates on the checkout service since about 2:15."
- "We don't know the root cause yet. Our current theory is the new database connection settings."
- "We've rolled back the last deployment, and error rates are going back to normal."
- "The issue is mitigated. We'll do a proper root-cause analysis tomorrow and share a post-mortem."
- "Next update in 15 minutes."


<div class="callout callout-pro">

**Professional Tip:** "I don't know yet, but I'm checking X" is a strong, professional sentence. It shows honesty and action. Guessing a cause that later turns out to be wrong damages trust far more than saying "not yet".

</div>


### Saying "it's not working" more precisely

| Vague | Precise |
|---|---|
| The API is not working. | The /orders API is returning 500 errors for about 10 percent of requests. |
| The page is not coming. | The dashboard page shows a blank screen after login. |
| The build is failing. | The build fails at the lint step — there's an unused import in utils.py. |
| The test is not passing. | The login test fails on CI but passes locally. It might be flaky. |
| The issue is coming again. | The bug is back. It looks like a regression from Monday's release. |


<div class="callout callout-indian">

**Indian English Note:** In India, people often say "the issue is coming" or "the error is coming". Indian colleagues understand it, but international colleagues may find it unusual. More widely understood: "I'm getting an error", "We're seeing the issue again", "The error appears when…", "The bug is back".

</div>



<div class="callout callout-mistake">

**Common Mistake:** <span class="lbl-wrong">Wrong:</span> *The app is getting crashed.* <span class="lbl-right">Right:</span> *The app crashes.* / *The app is crashing.* (**Crash** works without "get" when the app itself stops.) <span class="lbl-wrong">Wrong:</span> *I am not able to reproduce it since morning.* <span class="lbl-right">Right:</span> *I haven't been able to reproduce it since this morning.*

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Bug વિશે બોલતી વખતે ચાર વાતો કહો: શું થાય છે, ક્યારે થાય છે, કેટલી વાર થાય છે, અને કેટલા users ને અસર થાય છે. Root cause એટલે મૂળ કારણ; workaround એટલે કામચલાઉ ઉપાય; regression એટલે જે પહેલાં બરાબર ચાલતું હતું તે નવા change પછી બગડ્યું. "Not working" કહેવાને બદલે ચોક્કસ error કહો.

</div>


## 21.6 Asking for Clarification

Many Gujarati-speaking professionals feel shy about asking questions. They worry it will look like they did not understand. In reality, **good clarification questions make you look careful and senior**. Starting work on a wrong understanding is the real risk.

### When you didn't hear or follow

- "Sorry, I didn't catch that. Could you say that again?"
- "Sorry, you broke up for a second. Could you repeat the last part?" (for bad audio)
- "Could you slow down a little? I want to make sure I get the details."
- "Sorry, which service did you say — billing or payments?"

### When you heard but are not sure what it means

- "Could you clarify what you mean by 'real-time'? Do you mean within a second, or within a few minutes?"
- "When you say 'the dashboard', do you mean the admin dashboard or the customer one?"
- "Could you give me an example of a case where this would happen?"
- "What does 'done' look like for this ticket?"
- "Is this a must-have for this release, or a nice-to-have?"

### Checking your understanding (paraphrasing back)

This is the most powerful technique. Repeat the request in your own words and let the other person confirm or correct.

- "Just to make sure I understand: you'd like the export to include cancelled orders, but not test orders. Is that right?"
- "So, if I've understood correctly, the priority is the login bug first, and the report can wait until next week?"
- "Let me repeat that back to check: the client wants the API to stay backwards compatible, so we can't remove the old field yet."

### Asking about priority, scope and people

- "If I can only finish one of these by Friday, which one matters more?"
- "Is this in scope for this sprint?"
- "Who's the best person to ask about the payment flow?"
- "Is there a design or a spec I can look at?"
- "Do we have a deadline for this, or is it flexible?"

### A short dialogue

**Sameer (product manager):** We need the reports page to be faster before the client demo.

**Krupa (developer):** Sure. Just to make sure I understand — when you say faster, is there a target? For example, under two seconds?

**Sameer:** Ideally under three. Right now it's about ten.

**Krupa:** Got it. And is that for all customers, or mainly the big accounts? The big ones are the slowest.

**Sameer:** Mainly the big ones. The demo is with one of them.

**Krupa:** Okay. And when is the demo?

**Sameer:** Next Thursday.

**Krupa:** Great, thanks. I'll look into it today and tell you by tomorrow whether three seconds is realistic.


<div class="callout callout-indian">

**Indian English Note:** "I have a doubt" is very common in India and means "I have a question". International colleagues may understand "doubt" as "I don't believe it" or "I think this is wrong". More widely understood: "I have a question", "Can I ask something about…?", "I'm not clear on one point."

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** પ્રશ્ન પૂછવો એ નબળાઈ નથી; ખોટી સમજ સાથે કામ શરૂ કરવું એ સાચું જોખમ છે. સૌથી ઉપયોગી રીત: સામેની વ્યક્તિની વાત તમારા શબ્દોમાં ફરી કહો — "Just to make sure I understand, …" — અને પૂછો "Is that right?" (વધુ માટે Chapter 13.7 અને 19.11 જુઓ.)

</div>


## 21.7 Progress, Blockers, and Deadlines

Managers do not expect everything to go perfectly. They expect **no surprises**. The three rules for talking about progress and problems are: be **honest**, be **early**, and bring **a plan**.

### Describing progress

| Situation | Chunks |
|---|---|
| Finished | I've finished… / …is done and merged. / …is deployed to staging. |
| Partly done | I'm about halfway through… / The backend part is done; the UI is still in progress. |
| On track | It's on track for Friday. / I should be able to finish it by Wednesday. |
| Slower than planned | It's taking longer than I expected because… |
| Not started | I haven't started on it yet — I'll pick it up after… |
| Waiting | I'm waiting on the design team for the final screens. |

### The blocker formula

A **blocker** is something that stops you from continuing. When you report one, use three parts:

1. **What** you're blocked on.
2. **What you've already tried.**
3. **What you need**, from whom, and by when.

**Formula:** "I'm blocked on **X**. I've tried **Y**. Could you **Z**?"

Examples:

1. "I'm blocked on the staging deployment. I've checked the pipeline logs and re-run it twice, but it fails at the Helm step with a permissions error. Dev, could you check whether my role has access to the staging namespace?"
2. "I'm stuck on the payment webhook. I've followed the documentation and tested with their sandbox, but we're not receiving any events. Rohan, you set up the last integration — could we spend 15 minutes on it after lunch?"
3. "I'm waiting for API credentials from the client. I emailed their IT team on Monday and followed up yesterday. Priya, could you mention it on today's client call? Without it, I can't start the integration."
4. "I can't move forward with the migration until we decide on the new schema. I've written up two options in the doc. Could we decide on it in tomorrow's design meeting?"

Notice: each one shows effort, is specific, and makes the request easy to say yes to.


<div class="callout callout-mistake">

**Common Mistake:** <span class="lbl-wrong">Wrong:</span> *I am having one blocker. Database is not working. Please do it.* <span class="lbl-right">Right:</span> *I'm blocked on database access. I've tried resetting my password, but I still get "permission denied". Could you check my access to the reporting database?* A vague blocker sounds like a complaint; a specific one sounds like a plan.

</div>


### Raising a deadline risk early

Bad news gets worse with time. If you think you might miss a deadline, say it **as soon as you know**, not on the last day.

**Template:** risk → reason → what you can deliver → options → question.

"I want to flag a risk on the reporting feature. I don't think I'll be able to finish all of it by Friday. The main reason is that the client's data has many more edge cases than we expected — some invoices have three different currencies. I can deliver the basic report by Friday, and the multi-currency part by next Wednesday. Alternatively, if Friday is fixed, I could ask Neha to help with the testing. Which would you prefer?"

Useful chunks:

- "I want to flag a risk." / "Just a heads-up: …" (heads-up = an early warning)
- "I'm not confident we can finish it by Friday."
- "Realistically, it'll be Tuesday."
- "If we drop the export feature, we can still make the deadline."
- "Would it be okay to move the deadline to Monday?"

### Making commitments you can keep

Gujarati politeness sometimes makes us say "Yes, sure, it will be done" even when we are not sure. In professional English, an **honest, conditional** answer is more respectful than a confident "yes" that later fails.

| Overconfident | Honest and professional |
|---|---|
| Yes, it will be done by EOD. | I think I can finish it today, but I'll know better after lunch. I'll update you by 3. |
| No problem, I'll do everything. | I can do the first two this week. The third one will have to wait until next week. |
| Sure, sure. | Let me check how long it will take, and I'll get back to you within an hour. |
| It's almost done. (when it isn't) | The main logic is done. Testing and the edge cases will take another day. |


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** આપણને "ના" કહેવું કે "મોડું થશે" કહેવું અઘરું લાગે છે. પણ professional દુનિયામાં વહેલી અને સાચી માહિતી સૌથી વધુ માન અપાવે છે. Blocker કહો ત્યારે ત્રણ વાત કહો: મારું કામ શેમાં અટક્યું છે, મેં અત્યાર સુધી શું try કર્યું, અને મારે કોની પાસેથી શું મદદ જોઈએ છે. Deadline નું જોખમ હોય તો છેલ્લા દિવસે નહીં, તરત કહો — અને સાથે એક plan આપો.

</div>


## 21.8 Daily Stand-ups

A **stand-up** (or daily scrum) is a short daily meeting, usually 10–15 minutes, where each person gives a quick update. Your turn should take **30 to 60 seconds**. Stand-ups are the best daily speaking practice you have — use them.

### Common formats

**Format A — Yesterday / Today / Blockers** (most common)

1. What I did yesterday.
2. What I'm doing today.
3. Any blockers.

**Format B — Progress towards the goal** (used by many modern teams)

1. Where my ticket or goal stands.
2. What's next.
3. Anything I need from others.

### Tenses in a stand-up

| Part | Tense | Example |
|---|---|---|
| Finished work | Simple past | Yesterday I fixed the login bug. |
| Result that matters now | Present perfect | I've opened a PR for it. |
| Today's plan | going to / I'll / I'm planning to | Today I'm going to start on the export API. |
| Ongoing | Present continuous | I'm still working on the caching layer. |
| Blockers | Present simple / continuous | No blockers. / I'm waiting on access to the logs. |

### Twelve model stand-ups

1. **Backend developer, normal day:** "Yesterday I finished the refund endpoint and opened a PR. Today I'll address the review comments and then start on the webhook retries. No blockers."
2. **Frontend developer:** "I worked on the new filters on the orders page — the UI is done, but I still need to connect it to the API. That's the plan for today. I might need fifteen minutes with Karan to confirm the query parameters."
3. **QA engineer:** "Yesterday I tested the checkout flow on Android and logged three bugs — two are minor, one is a crash on older phones. Today I'll retest the fixes that came in last night and start the regression suite for Friday's release. No blockers."
4. **ML engineer:** "I ran the new evaluation set against both prompts. The new prompt is better on accuracy, but it's about 30 percent slower. I'll share the numbers in the channel after this. Today I'm going to try a smaller model to see if we can keep the quality and get the speed back."
5. **Blocked:** "I'm still blocked on the staging database. I raised a ticket with the infra team yesterday, but there's no update yet. Dev, could you take a look after the stand-up? Meanwhile, I'm writing unit tests so the time isn't wasted."
6. **Taking longer than expected:** "The migration is taking longer than I expected. There are more old records with missing fields than we thought. I'll need about two more days. I'll update the ticket and let Priya know about the new estimate."
7. **On-call engineer:** "I was on call yesterday. We had one alert at night — the queue was backing up because a worker crashed. I restarted it, and I've created a ticket to find the root cause. Today I'm working on that ticket."
8. **Not much progress:** "Honestly, not much progress yesterday — most of my day went into the client call and helping Anjali with her setup. Today I'm fully on the search ticket."
9. **Helping a teammate:** "I paired with Parth on the flaky checkout test. We found that it depended on the order of the test data — it's fixed now. Today I'm back on my own ticket, the user import."
10. **Before leave:** "I've finished the email templates and they're merged. Just a reminder that I'm on leave tomorrow and Friday. I've handed over the open review to Meera, and my notes are in the ticket."
11. **Research / spike:** "Yesterday I compared two vector databases for the RAG project. I've written a short summary with pros and cons — I'll share it today. My recommendation is to start with pgvector, because we already use PostgreSQL. Today I'll build a small prototype."
12. **Waiting on someone else:** "The API changes are ready, but I'm waiting on the design team for the final error messages. In the meantime, I'll pick up the logging ticket."

### Taking discussions "offline"

Stand-ups are for updates, not long discussions. If a topic needs more time, say:

- "Let's take this offline." (= discuss it outside this meeting)
- "Can we discuss this after the stand-up?"
- "Karan, can you and I sync on this after the call?"
- "I'll start a thread on Slack so we don't hold everyone up."

### Stand-up mistakes to avoid

- **Too much detail:** Nobody needs the name of every function you touched. Give the result.
- **Only activity, no result:** "I was working on the ticket" says little. "I've finished the backend part; the UI is next" says a lot.
- **Hiding a blocker:** If you were stuck all day, say so — that's exactly what the stand-up is for.
- **Reading a script in a flat voice:** Write three keywords on a sticky note, not full sentences.


<div class="callout callout-speak">

**Speak Aloud:** Before tomorrow's stand-up, write three keywords for yesterday, three for today and one for blockers. Say your update aloud twice at your desk, timing yourself. Aim for 30–45 seconds.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Stand-up માં 30 થી 60 સેકન્ડમાં ત્રણ વાત કહો: ગઈકાલે શું કર્યું (simple past — "I fixed"), આજે શું કરશો ("I'll…", "I'm going to…"), અને કોઈ blocker છે કે નહીં. દરેક function ની વિગત ન આપો; પરિણામ કહો. લાંબી ચર્ચા માટે "Let's take this offline" કહો.

</div>


## 21.9 Code Reviews

A code review is a conversation in writing. The words you choose decide whether your teammate feels **helped** or **attacked**. Good reviewers are clear about the problem and gentle with the person.

### Suggesting, not demanding

Short commands ("Change this.", "Wrong.") feel rude in English, even if you don't mean them that way. Turn commands into **questions** or **suggestions**, use **we**, and give a **reason**.

| Sounds demanding | Sounds collaborative |
|---|---|
| Change this name. | nit: Could we rename *uc* to *user_count*? It'd be easier to read. |
| This is wrong. | I think this might fail when the list is empty. What do you think? |
| Why did you do this? | Could you help me understand why we need a global here? I might be missing context. |
| Use a dictionary. | What do you think about using a dictionary here? Lookups would be faster. |
| Add tests. | Could we add a test for the empty-input case? |
| This will not scale. | I'm a bit worried about memory here — this loads every row at once. Would pagination work? |
| Don't hardcode the URL. | Should this URL come from config? Then we can change it per environment. |
| Remove this. | Is this print statement still needed, or was it for debugging? |

### Comment labels

Many teams start comments with a label so the author knows how important each comment is:

- **nit:** a very small point (style, naming, a typo). The author can ignore it. "nit: extra blank line here."
- **suggestion:** an idea to consider, not required. "suggestion: we could use a dataclass here."
- **question:** you want to understand, not necessarily change. "question: is this endpoint called by the mobile app too?"
- **blocking:** or **must fix:** this needs to change before merging. "blocking: this query isn't parameterised, so it's open to SQL injection."
- **non-blocking:** or **optional:** fine to merge without it.

### Phrases for review comments

- "Could we…?" / "What do you think about…?" / "Have you considered…?"
- "I wonder if… would be simpler."
- "Would it make sense to move this into a helper function?"
- "I might be wrong, but I think this could cause an N+1 query."
- "Not a big deal, but…"
- "Happy to discuss — maybe there's a reason I'm not seeing."

### Praise specifically

A good review also says what is **good**. Specific praise is worth more than "LGTM" (looks good to me):

- "Nice — this is much easier to read than the old version."
- "Great test coverage on the edge cases."
- "Smart use of a context manager here."
- "Thanks for the clear PR description; it made reviewing easy."

### Responding to review comments gracefully

| Situation | Response |
|---|---|
| You agree | Good catch, thanks! Fixed in the latest commit. |
| Small change done | Makes sense — updated. / Done. |
| You partly agree | Good point — I've renamed it. I've kept the loop, though, because the list is never more than 10 items. Happy to change it if you feel strongly. |
| You disagree | I see what you mean. I went with this approach because it avoids a second database call. Would you be okay keeping it, or shall we discuss? |
| You don't understand | Could you say a bit more? Do you mean moving it to the service layer, or into a separate module? |
| Good idea, but not now | Great idea. I'd like to keep this PR small, so I've created a separate ticket for it. |
| Thread too long | This thread is getting long — shall we jump on a quick call? |

### Asking for a review

- "Could you take a look at my PR when you get a chance?"
- "This one is small — it should only take five minutes."
- "It's blocking tomorrow's release, so today would be really helpful."
- "I'd especially like your eyes on the caching logic."

### A PR description template

```
Title: Add retry logic to the payment webhook handler

What
- Retries failed webhook deliveries up to 3 times, with exponential backoff.

Why
- Some webhooks fail because of temporary network errors (see ticket PAY-412).

How to test
1. Run the unit tests for the webhooks module.
2. On staging, send a failing webhook from the sandbox and check the retry logs.

Notes
- No database changes.
- Open question: should we alert the on-call engineer after the third failure?
```


<div class="callout callout-indian">

**Indian English Note:** "Please approve my PR ASAP" or "Kindly do the needful on my PR" can feel like pressure to international colleagues. More widely understood and friendlier: "Could you review my PR when you get a chance? It's blocking the release, so today would be great."

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Code review માં comment code વિશે હોય છે, તમારા વિશે નહીં. Comment લખતી વખતે આદેશ ("Change this") ની જગ્યાએ પ્રશ્ન કે સૂચન વાપરો ("Could we…?", "What do you think about…?") અને કારણ પણ લખો. કોઈ તમારા code માં ભૂલ બતાવે તો "Good catch, thanks!" કહો — એ નમ્ર અને professional છે. અસહમત હો તો કારણ સાથે નમ્રતાથી કહો.

</div>


## 21.10 Team Discussions and Technical Decisions

In design meetings and technical discussions, the best ideas do not always win — the **clearly explained** ideas win. If you are quiet by nature, this section is especially for you.

### Giving your opinion

- "I think we should…" / "In my opinion, …" (a bit more formal)
- "My preference would be…" / "I'd lean towards…, mainly because…"
- "In my experience, …"
- "From what I've seen in the logs, …" (opinion based on evidence — very strong)

### Presenting options and trade-offs

- "I see two options. Option one is… Option two is…"
- "The trade-off is speed versus cost."
- "Redis would be faster, **but** we'd have to handle cache invalidation."
- "**It depends on** how much traffic we expect."
- "**On the one hand**, a managed service saves us maintenance. **On the other hand**, it locks us in to one vendor."
- "If we go with SQS, we don't need to run anything ourselves, **whereas** with RabbitMQ we'd have more control."

### Disagreeing politely: from soft to firm

| Level | Phrase |
|---|---|
| Very soft | That's a good point. I just wonder if… |
| Soft | I see what you mean, but I'm not sure that would work for our case. |
| Neutral | I have a slightly different view. I think… |
| Firm but polite | I'm concerned about this approach because… |
| Strong (use rarely) | I strongly disagree — I think this would cause serious problems with… |

Always give a **reason** and, if you can, an **alternative**: "I'm concerned that a nightly batch job means users see old data for up to a day. Could we process changes with a queue instead?"

### Inviting others and handling interruptions

- "What do you think, Meera?" / "Does anyone see a problem with this?"
- "Sorry to jump in — can I add something quickly?"
- "Sorry, can I just finish my point?" (when someone interrupts you)
- "Building on what Rohan said, …"
- "Can we go back to the cost question for a moment?"

### Reaching a decision

- "So it sounds like we're going with option two."
- "Let's go with PostgreSQL for now and revisit it if we hit limits."
- "Can we agree on this and move on?"
- "Who's going to write up the decision?"

**Disagree and commit:** Sometimes the team decides against your view. A mature response is: "I still have some concerns about the cost, but I'm happy to go with this. Let's keep an eye on the monthly bill." This shows you are a team player and still honest.

### A model discussion

The team is deciding how to serve an LLM for a new document-summary feature.

**Meera (tech lead):** We need to decide whether to use a hosted model API or self-host an open-source model. Rohan, you looked into this?

**Rohan:** Yes. A hosted API is the fastest way to start — no GPUs to manage. But at our expected volume, the monthly cost could get high.

**Anjali:** Can I add something? I think cost is important, but I'm a bit concerned about the team's time. Self-hosting means we'd need to manage GPU servers, scaling and model updates. None of us has done that in production yet.

**Rohan:** That's fair. Though in a year, self-hosting would probably be cheaper.

**Anjali:** I agree it might be. My suggestion would be to start with the hosted API, measure the real usage for two or three months, and then decide based on actual numbers rather than estimates.

**Meera:** I like that. Does anyone see a problem with it?

**Rohan:** No, that makes sense. We should design the code so we can switch providers easily, though.

**Meera:** Good point. So we're going with the hosted API for now, behind our own interface, and we'll revisit in three months. Anjali, could you write up the decision in the design doc?

**Anjali:** Sure, I'll share it by tomorrow.

Notice how Anjali: asks to speak ("Can I add something?"), acknowledges the other view ("I agree it might be"), gives a reason, and proposes a practical next step. That is how a quiet person becomes influential.


<div class="callout callout-tip">

**Tip:** If speaking in meetings makes you nervous, prepare **one point** before the meeting and say it in the first ten minutes. The longer you wait, the harder it feels. Starting with "Building on what X said…" is an easy way in.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Meeting માં અસહમતિ બતાવવી એ અપમાન નથી; સારી team માં એ જરૂરી છે. ફક્ત ત્રણ વાત ધ્યાનમાં રાખો: સામેની વ્યક્તિની વાત સ્વીકારો ("I see what you mean"), તમારું કારણ આપો ("because…"), અને વિકલ્પ સૂચવો ("Could we…?"). Team તમારા વિચાર વિરુદ્ધ નિર્ણય લે, તો પણ સહકાર આપો — એને "disagree and commit" કહે છે.

</div>


## 21.11 Explaining Technical Ideas to Non-Technical Colleagues

Sales, HR, finance, clients and senior managers often need to understand technical work without the details. Your job is to translate — not from English to Gujarati, but from **technical** to **everyday**.

### Four principles

1. **Start with what it means for them.** "Customers will see their reports twice as fast" comes before "we added a Redis cache".
2. **Remove or explain jargon.** Instead of "the p95 latency regressed", say "for some customers, the page became slower".
3. **Use one good analogy.** One clear picture is better than three mixed ones.
4. **Check understanding kindly.** "Am I explaining this clearly?" is kinder than "Did you understand?" because it puts the responsibility on you.

### Useful chunks

- "In simple terms, …" / "The short version is…"
- "Think of it like…" / "It's a bit like…"
- "What this means for you is…"
- "The good news is… The not-so-good news is…"
- "Is that helpful?" / "Would it help if I gave an example?"

### Analogies that work well

| Technical idea | Everyday analogy |
|---|---|
| API | A waiter: you give your order, the waiter brings food from the kitchen; you never go into the kitchen yourself. |
| Cache | Keeping the chai masala box next to the stove instead of in the storeroom. |
| Database index | The index at the back of a book: you jump straight to the right page. |
| Load balancer | The guard at a bank who sends each customer to a free counter. |
| Queue | The token system at a passport office: everyone is served in order. |
| Latency vs throughput | Latency is how long one rickshaw ride takes; throughput is how many people the BRTS carries per hour. |
| Technical debt | A loan: quick money now, but you pay interest later until you repay it. |
| Bug found in production | A spelling mistake found after the wedding cards are printed: much costlier to fix. |
| Encryption | A locked box that only the receiver has the key to. |
| Version control (Git) | A full history of every change, so we can go back to any earlier version. |
| Large language model | A very well-read assistant that writes by predicting likely next words: fluent, but not always right. |
| Hallucination | A confident student who guesses instead of saying "I don't know". |
| RAG | An open-book exam: the model reads our documents before it answers. |
| Embeddings | Placing sentences on a map so that sentences with similar meanings are close together. |
| Fine-tuning | Training a capable new employee on our company's specific tasks. |

### Model: explaining a delay to a non-technical account manager

**Hetal (account manager):** The client is asking why the new reports feature is late. What should I tell them?

**Jignesh (developer):** In simple terms, the reports were slow because the system was collecting the data one small piece at a time — like going to the shop ten times to buy ten items instead of going once with a list. We've changed it to collect everything in one trip. The good news is that it's now about five times faster. The not-so-good news is that we found some old data in the wrong format, so we need two more days to clean it up safely. We'd rather do it properly than show the client wrong numbers.

**Hetal:** Okay, so I can say it'll be ready on Thursday, and it'll be much faster?

**Jignesh:** Exactly. And if it helps, I can join the call and explain it.


<div class="callout callout-pro">

**Professional Tip:** Avoid making non-technical people feel slow. Never say "It's very simple" or "Basically, as everyone knows…". Say "Good question" and explain calmly. People remember how you made them feel.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Non-technical વ્યક્તિને સમજાવતી વખતે પહેલા તેમને શું ફાયદો કે અસર થશે તે કહો, પછી એક સરળ ઉદાહરણ (analogy) આપો — જેમ કે cache એટલે ચૂલા પાસે રાખેલો ચા મસાલાનો ડબ્બો. "Did you understand?" ને બદલે "Am I explaining this clearly?" પૂછો; એમાં સામેની વ્યક્તિને ઓછું ખરાબ લાગે છે.

</div>


## 21.12 Talking About AI and Machine Learning Work

AI work has its own vocabulary. Many words come in **fixed pairs**: you *train* a model, *run* inference, *generate* embeddings, *run* an eval. Learn them as pairs.

### Core vocabulary

| Term | Simple meaning | Example |
|---|---|---|
| model | the trained system that makes predictions or generates text | We're using a smaller model for classification. |
| training | teaching a model using data | Training took about six hours on two GPUs. |
| inference | using a trained model to get outputs | Inference costs are now our biggest AWS expense. |
| training data / dataset | the examples used to train or test | We need more labelled data for the Gujarati intent classes. |
| label | the correct answer attached to an example | Each ticket is labelled as billing, technical or other. |
| fine-tuning | extra training of an existing model on our own data | We fine-tuned the model on 5,000 past support replies. |
| prompt | the instructions and input we give the model | I changed the prompt to ask for shorter answers. |
| system prompt | the fixed instructions that set the model's behaviour | The system prompt tells it to answer only from the provided sources. |
| token | a small piece of text the model processes | Long documents use a lot of tokens, so they cost more. |
| context window | how much text the model can consider at once | The whole contract doesn't fit in the context window. |
| embedding | a list of numbers that represents the meaning of text | We generate an embedding for each chunk. |
| vector database | a database that searches embeddings by similarity | The chunks are stored in a vector database. |
| retrieval | finding the most relevant documents for a question | Most wrong answers came from bad retrieval, not the model. |
| RAG | retrieval-augmented generation: retrieve documents, then generate an answer from them | RAG keeps answers grounded in our own documents. |
| hallucination | a confident but false or made-up output | The model hallucinated a refund policy that doesn't exist. |
| grounding | making answers rely on given sources | We improved grounding by requiring citations. |
| evaluation (eval) | measuring model quality on a fixed test set | Let's run the eval before we change the prompt again. |
| ground truth | the correct answers we compare against | Two reviewers created the ground truth for 300 questions. |
| accuracy | the share of all predictions that are correct | Accuracy alone is misleading when most tickets are "other". |
| precision | of the items the model marked "yes", how many were right | High precision means few false alarms. |
| recall | of all the real "yes" items, how many the model found | Low recall means we're missing real cases. |
| overfitting | doing well on training data but badly on new data | The model is overfitting; validation loss is going up. |
| temperature | a setting for how random the output is | We set the temperature to 0 for consistent answers. |
| guardrails | rules and checks that keep outputs safe | Guardrails block answers that include personal data. |

### Precision and recall in plain English

These two are often confused. Use one example and keep it.

Imagine a model that flags fraudulent payments.

- The model flags **100** payments as fraud. **80** of them really are fraud. So **precision** is 80 percent: *when the model says "fraud", it is right 80 percent of the time.*
- In total, there were **200** fraudulent payments that day. The model found **80** of them. So **recall** is 40 percent: *the model found only 40 percent of the real fraud.*

How to say it in a meeting:

- "Precision is good, but recall is low — we're catching only part of the fraud."
- "If we lower the threshold, recall will go up, but precision will probably go down, so we'll get more false alarms."
- "For this use case, missing fraud is worse than a false alarm, so I'd prioritise recall."

### Talking about trade-offs: quality, latency and cost

- "The larger model gives better answers, but it's slower and much more expensive per request."
- "We could reduce cost by caching answers to frequent questions."
- "Streaming the response makes it feel faster, even if total latency stays the same."
- "Adding a reranking step improved answer quality, but it added about 300 milliseconds."
- "If we shorten the retrieved context, we save tokens, but we risk missing the relevant passage."

### Making careful claims

AI results vary. Professional AI engineers speak **precisely** and **carefully**. Overclaiming damages trust when the model fails in front of a client.

| Overclaiming | Careful and accurate |
|---|---|
| The model is 100% accurate. | On our test set of 300 questions, it answered 276 correctly — about 92 percent. |
| The AI understands our documents. | The model uses the retrieved documents to generate its answer. |
| It never hallucinates now. | Hallucinations are much less frequent in our evals, but we still see some, so we keep human review. |
| The AI decided to refund the customer. | The model suggested a refund, and the agent approved it. |
| This will replace the support team. | This helps agents draft replies faster; an agent still reviews every reply. |

Useful hedging chunks: *in our tests*, *on this dataset*, *so far*, *in most cases*, *it seems to*, *we haven't tested it on…yet*.

### Model update: sharing an evaluation result (spoken)

"I've finished the evaluation of the new retrieval setup. We tested it on the same 300 questions as last time. Answer correctness went up from 81 to 88 percent, mainly because the reranker picks better passages. The main cost is latency: the median response time went from about 1.2 to 1.6 seconds. We also checked hallucinations by hand on a sample of 50 answers and found two, both on questions about pricing, where our documents are out of date. So my recommendation is: ship the reranker, and ask the content team to update the pricing pages. I've put the full results in the eval sheet."


<div class="callout callout-mistake">

**Common Mistake:** <span class="lbl-wrong">Wrong:</span> *The AI is thinking that the user wants a refund.* <span class="lbl-right">Right:</span> *The model classified the message as a refund request.* <span class="lbl-wrong">Wrong:</span> *We did the training of the model.* <span class="lbl-right">Right:</span> *We trained the model.* <span class="lbl-wrong">Wrong:</span> *The model is giving hallucination.* <span class="lbl-right">Right:</span> *The model is hallucinating.* / *The model produced a hallucination.*

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** AI ના શબ્દો જોડીમાં શીખો: train a model, run inference, generate embeddings, run an eval. Precision એટલે model એ "હા" કહ્યું તેમાંથી કેટલા સાચા હતા; recall એટલે ખરેખર જેટલા કેસ હતા તેમાંથી model કેટલા શોધી શક્યું. AI ના પરિણામ વિશે વધારે પડતો દાવો ન કરો — "100% accurate" ને બદલે "On our test set…" કહો.

</div>


## 21.13 Pronouncing Technical Words

Clarity matters more than accent (Chapter 18.1). You do not need a British or American accent. But some technical words are commonly mispronounced, and that can make a sentence hard to follow on a call. This section gives the most useful ones.

IPA below is General American unless marked. The respelling in capitals shows the **stressed syllable**.

### Everyday tech words

| Word | IPA | Sounds like | Note |
|---|---|---|---|
| cache | /kæʃ/ | KASH | Same as "cash". Not "kaysh", not "ka-SHAY". |
| queue | /kjuː/ | KYOO | Same as the letter Q. The "ueue" is silent. |
| data | /ˈdeɪtə/ or /ˈdætə/ | DAY-tuh or DAT-uh | Both fine. UK mostly says DAY-tuh. |
| query | /ˈkwɪri/ | KWEER-ee | Two syllables. |
| schema | /ˈskiːmə/ | SKEE-muh | "ch" sounds like "k". |
| route | /ruːt/ or /raʊt/ | ROOT or ROWT | UK says ROOT; many Americans say ROWT. |
| router | /ˈraʊtər/ | ROW-ter | UK often /ˈruːtə/ ROO-tuh. |
| width | /wɪdθ/ | WIDTH | End with the "th" sound. |
| height | /haɪt/ | HITE | No "th" at the end. Not "heighth". |
| suite | /swiːt/ | SWEET | As in "test suite". Same as "sweet". |
| integer | /ˈɪntɪdʒər/ | IN-ti-jer | Soft "g" like "j". |
| boolean | /ˈbuːliən/ | BOO-lee-un | Stress on the first syllable. |
| async | /ˈeɪsɪŋk/ | AY-sink | |
| daemon | /ˈdiːmən/ | DEE-mun | A background process. |
| regex | /ˈrɛdʒɛks/ | REJ-eks | Some say REG-eks; both are used. |
| tuple | /ˈtuːpəl/ or /ˈtʌpəl/ | TOO-pul or TUP-ul | Both are used. |
| enum | /ˈiːnʌm/ | EE-num | Some say EE-noom. |
| char | /tʃɑːr/ | CHAR | Also "car" or "care" — all are heard. |
| sudo | /ˈsuːduː/ | SOO-doo | Also SOO-doh. |
| cron | /krɑːn/ | KRON | |
| lambda | /ˈlæmdə/ | LAM-duh | The "b" is silent. |
| latency | /ˈleɪtənsi/ | LAY-tun-see | |
| throughput | /ˈθruːpʊt/ | THROO-put | Tongue between teeth for "th". |
| algorithm | /ˈælɡərɪðəm/ | AL-guh-ri-thum | Stress on the first syllable. |

### Tools, products and platforms

| Word | IPA | Sounds like | Note |
|---|---|---|---|
| Linux | /ˈlɪnəks/ | LIN-uks | Not "LIE-nux". |
| nginx | /ˌɛndʒɪn ˈɛks/ | EN-jin EKS | Said as "engine-x". |
| Kubernetes | /ˌkuːbərˈnɛtiːz/ | koo-ber-NET-eez | Also koo-ber-NAY-teez. Short form K8s: "kates" /keɪts/. |
| Azure | /ˈæʒər/ | AZH-er | UK also /ˈæzjʊə/ AZ-yoo-uh. |
| Docker | /ˈdɑːkər/ | DOCK-er | UK /ˈdɒkə/. |
| Redis | /ˈrɛdɪs/ | RED-iss | |
| PostgreSQL | /ˈpoʊstɡrɛs ˌkjuː ˈɛl/ | POHST-gres-kyoo-EL | Usually just "Postgres" /ˈpoʊstɡrɛs/. |
| MySQL | /ˌmaɪ ˌɛs kjuː ˈɛl/ | my-ess-kyoo-EL | "My-sequel" is also common. |
| Python | /ˈpaɪθɑːn/ | PIE-thon | UK /ˈpaɪθən/ PIE-thun. |
| Django | /ˈdʒæŋɡoʊ/ | JANG-goh | The "D" is silent. |
| Ubuntu | /ʊˈbʊntuː/ | oo-BOON-too | Stress on the second syllable. |
| Apache | /əˈpætʃi/ | uh-PATCH-ee | |
| YAML | /ˈjæməl/ | YAM-ul | Rhymes with "camel". |
| Vue | /vjuː/ | VYOO | Same as "view". |
| Jira | /ˈdʒɪrə/ | JEER-uh | |
| Kafka | /ˈkɑːfkə/ | KAHF-kuh | |
| Grafana | /ɡrəˈfɑːnə/ | gruh-FAH-nuh | |
| Jupyter | /ˈdʒuːpɪtər/ | JOO-pi-ter | Like the planet Jupiter. |
| NumPy | /ˈnʌmpaɪ/ | NUM-pie | |
| PyTorch | /ˈpaɪtɔːrtʃ/ | PIE-torch | |
| Git | /ɡɪt/ | GIT | Hard "g" as in "go". |

### Acronyms: letters or a word?

Some acronyms are spelled out letter by letter; others are said as a word. Stress usually falls on the **last letter** when you spell one out: a-p-**I**, u-r-**L**.

| Said as letters | Said as a word | Both are common |
|---|---|---|
| API /ˌeɪ piː ˈaɪ/ | JSON /ˈdʒeɪsən/ (JAY-sun) | SQL: "sequel" /ˈsiːkwəl/ or S-Q-L /ˌɛs kjuː ˈɛl/ |
| URL /ˌjuː ɑːr ˈɛl/ | GUI /ˈɡuːi/ (GOO-ee) | GIF: /ɡɪf/ or /dʒɪf/ |
| AWS, CLI, IDE, LLM, GPU | SaaS /sæs/ (SASS) | JWT: "jot" /dʒɑːt/ or J-W-T |
| CI/CD (see-eye-see-dee) | REST /rɛst/, CRUD /krʌd/ | NoSQL: "no-sequel" or no-S-Q-L |
| npm (en-pee-em) | RAG /ræɡ/, ASCII /ˈæski/ (ASK-ee) | OAuth: /ˈoʊ ɔːθ/ OH-awth |

### The famous debates

- **GIF:** The creator said "jif" /dʒɪf/, but many people say "ghif" /ɡɪf/. Both are understood everywhere.
- **SQL:** "Sequel" is common in the US, especially for Microsoft SQL Server. Many people say S-Q-L, which matches the official pronunciation of some products. Both are fine.
- **data:** DAY-tuh or DAT-uh. Both fine. In India, "DAA-ta" is also common and understood.
- **char:** "char", "car" and "care" are all used by experienced programmers.

**Rule for all debates:** follow what your team uses, and never correct a colleague's pronunciation in a meeting.

### Stress in word families

Many technical words change stress when they change form. Wrong stress is a bigger clarity problem than a wrong vowel.

| Word | Stress | Related word | Stress |
|---|---|---|---|
| develop /dɪˈvɛləp/ | de-VEL-op | developer /dɪˈvɛləpər/ | de-VEL-op-er |
| analyse /ˈænəlaɪz/ | AN-a-lyse | analysis /əˈnæləsɪs/ | a-NAL-y-sis |
| architecture /ˈɑːrkɪtɛktʃər/ | AR-chi-tec-ture | architectural /ˌɑːrkɪˈtɛktʃərəl/ | ar-chi-TEC-tur-al |
| configure /kənˈfɪɡjər/ | con-FIG-ure | configuration /kənˌfɪɡjəˈreɪʃən/ | con-fig-u-RA-tion |
| authenticate /ɔːˈθɛntɪkeɪt/ | au-THEN-ti-cate | authentication /ɔːˌθɛntɪˈkeɪʃən/ | au-then-ti-CA-tion |
| component /kəmˈpoʊnənt/ | com-PO-nent | parameter /pəˈræmɪtər/ | pa-RAM-e-ter |

**Noun vs verb stress:** some words are stressed on the first syllable as nouns and the second as verbs.

1. an **UP**date /ˈʌpdeɪt/ — to up**DATE** /ʌpˈdeɪt/: "I'll up**DATE** the ticket. The **UP**date is live."
2. a **RE**cord /ˈrɛkərd/ — to re**CORD** /rɪˈkɔːrd/: "We re**CORD** every request. Each **RE**cord has a timestamp."
3. an **IN**crease /ˈɪnkriːs/ — to in**CREASE** /ɪnˈkriːs/: "Latency will in**CREASE**. We saw an **IN**crease after the release."
4. an **IM**port /ˈɪmpɔːrt/ — to im**PORT** /ɪmˈpɔːrt/: "You can im**PORT** the module. Remove the unused **IM**port."
5. **PRO**gress /ˈprɑːɡrɛs/ — to pro**GRESS** /prəˈɡrɛs/: "Good **PRO**gress this week."

### Sounds to watch for Gujarati speakers

- **v and w** (Chapter 18.5): *version, server, variable, vector* use /v/ (top teeth on lower lip); *workflow, webhook, Windows, WebSocket* use /w/ (round lips, no teeth).
- **th**: *throughput, thread, method, authentication* use /θ/ — tongue lightly between the teeth, not "t" or "d".
- **z**: *Azure, zone, resize, visualise* use a buzzing /z/ or /ʒ/, not "j".
- **Final clusters** (Chapter 18.6): *tests* /tɛsts/, *requests* /rɪˈkwɛsts/, *scripts* /skrɪpts/. Don't drop the last /s/ or /t/, and don't add a vowel ("testa").
- **schedule**: US /ˈskɛdʒuːl/ (SKEJ-ool), UK /ˈʃɛdjuːl/ (SHED-yool). Both fine.


<div class="callout callout-speak">

**Speak Aloud:** Read each table row aloud: the word three times, then a sentence: "Let's clear the cache." "The job is in the queue." "We deploy on Kubernetes." "The service runs behind nginx." Record yourself (Chapter 20.8) and compare with a dictionary's audio.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** ઉચ્ચારમાં મુખ્ય વાત સ્પષ્ટતા છે, accent નહીં. ખાસ ધ્યાન આપો: cache નો ઉચ્ચાર "cash" જેવો છે, queue નો "Q" જેવો. શબ્દ પર ભાર (stress) સાચી જગ્યાએ આપો — de-VEL-op-er, a-NAL-y-sis. v અને w નો ફરક રાખો: version માં દાંત હોઠ પર, workflow માં હોઠ ગોળ. GIF કે SQL જેવા શબ્દોના બે ઉચ્ચાર ચાલે છે — team જે વાપરે તે વાપરો.

</div>


## Common Mistakes

These are the mistakes teachers hear most often from Gujarati-speaking software professionals. Each one is easy to fix once you notice it.

| Wrong | Right | Why |
|---|---|---|
| Myself Parth, working as developer. | I'm Parth. I work as a developer. | "Myself" is not used to introduce yourself (Chapter 3.3). |
| I am working here since two years. | I've been working here for two years. | Present perfect + "for" + period of time. |
| Yesterday I have deployed it. | Yesterday I deployed it. | A finished past time ("yesterday") takes the simple past. |
| Please give a feedback. | Could you give me some feedback? | "Feedback" is uncountable. |
| The datas are in S3. | The data is in S3. | "Data" has no "s" plural at work. |
| I wrote many codes. | I wrote a lot of code. | "Code" (software) is uncountable. |
| I have a doubt in this API. | I have a question about this API. | "Doubt" can sound like disbelief internationally. |
| The error is coming. | I'm getting an error. / The error appears when… | More widely understood. |
| The app is getting crashed. | The app crashes. / The app is crashing. | "Crash" doesn't need "get" here. |
| Request is going to gateway. | The request goes to the gateway. | Present simple for how a system works; use "the". |
| It is not working. | The /login endpoint returns a 500 error. | Be specific: what, where, how. |
| Change this. (in a review) | Could we change this to…? It would… | Questions and reasons sound collaborative. |
| Yes, it will be done by EOD. (when unsure) | I'll know by 3 p.m. whether I can finish today. | Honest commitments build trust. |
| We did the training of the model. | We trained the model. | Use the verb directly. |
| The AI is thinking the user is angry. | The model classified the message as negative. | Describe what the model does, not human thinking. |
| Did you understand? (to a client) | Am I explaining this clearly? | Puts the responsibility on you; sounds kinder. |
| ka-SHAY (cache) / KYOO-ee (queue) | KASH / KYOO | Common pronunciation errors. |

## Remember This

- **Introduce your work** with role → team → main work → current focus. Have a 15-second and a 60-second version ready.
- **Projects** follow problem → solution → my role → impact. Use "we" for the team and "I" for your part. Never invent numbers.
- **Architecture**: start high-level, follow one request, connect parts with *first, then, which, if, once, finally*. Use the present simple.
- **Bugs**: say what happens, when, how often, and the impact. Learn *reproduce, root cause, workaround, regression, flaky*.
- **Clarify** by paraphrasing back: "Just to make sure I understand…"
- **Blockers**: "I'm blocked on X. I've tried Y. Could you Z?" Raise deadline risks early, with a plan.
- **Stand-ups**: 30–60 seconds, results not activities, blockers out loud.
- **Code reviews**: questions and reasons, labels like *nit:*, specific praise; respond with "Good catch, thanks!"
- **Discussions**: acknowledge, give a reason, offer an alternative; disagree and commit.
- **Non-technical listeners**: impact first, one analogy, "Am I explaining this clearly?"
- **AI work**: learn verb pairs (train a model, run inference, run an eval); explain precision and recall with one example; make careful claims.
- **Pronunciation**: cache = KASH, queue = KYOO, de-VEL-op-er, a-NAL-y-sis. Follow your team in debates like GIF and SQL.


<div class="callout callout-remember">

**Remember This:** Clear and honest beats clever and complicated. A simple sentence said calmly — "I'm not sure yet; I'll check and get back to you by 4" — is more professional than a long, impressive sentence that hides the truth.

</div>


## Vocabulary Review

| Word or phrase | Meaning | ગુજરાતી | Example |
|---|---|---|---|
| be responsible for | have as your job | ની જવાબદારી હોવી | I'm responsible for the search service. |
| impact | the effect or result | અસર | The impact was a faster checkout. |
| hit (an endpoint) | send a request to | endpoint ને request મોકલવી | The app hits the /login endpoint. |
| latency | time for one request | એક request માં લાગતો સમય | Latency is under 200 ms. |
| throughput | amount handled per time | એક સમયમાં સંભાળાતું કામ | Throughput doubled after scaling. |
| bottleneck | the slowest part | અડચણરૂપ ભાગ | The database is the bottleneck. |
| reproduce | make a bug happen again | ભૂલ ફરીથી ઉભી કરવી | I can reproduce it locally. |
| root cause | the real reason | મૂળ કારણ | The root cause was a config change. |
| workaround | a temporary solution | કામચલાઉ ઉપાય | Refreshing is a workaround. |
| regression | a new break in old features | જૂનું ચાલતું હતું તે બગડવું | It's a regression from v2.3. |
| flaky test | a test with random results | અસ્થિર test | That flaky test failed again. |
| edge case | an unusual situation | અસામાન્ય સ્થિતિ | Empty input is an edge case. |
| roll back | return to the old version | જૂના version પર પાછા જવું | We rolled back the release. |
| blocker | something that stops progress | અવરોધ | My blocker is database access. |
| heads-up | an early warning | અગાઉથી જાણ | Just a heads-up: I'm on leave Friday. |
| take offline | discuss later, outside the meeting | પછી અલગથી ચર્ચા કરવી | Let's take this offline. |
| nit | a very small review point | નાનો મુદ્દો | nit: typo in the comment. |
| good catch | thanks for finding a mistake | સારું પકડ્યું | Good catch — fixed. |
| trade-off | gaining one thing, losing another | એક ફાયદા માટે બીજું જતું કરવું | The trade-off is cost versus speed. |
| disagree and commit | support a decision you disagreed with | અસહમત હોવા છતાં સહકાર આપવો | I'll disagree and commit. |
| analogy | a comparison to explain something | ઉપમા / સરખામણી | An API is like a waiter. |
| inference | using a trained model | તાલીમ પામેલા model નો ઉપયોગ | Inference takes 1.2 seconds. |
| fine-tune | train an existing model further | model ને વધુ તાલીમ આપવી | We fine-tuned it on our data. |
| embedding | numbers representing meaning | અર્થ દર્શાવતા આંકડા | We store embeddings in pgvector. |
| hallucination | confident false output | ખોટી, ઘડી કાઢેલી માહિતી | We found two hallucinations. |
| precision | how many "yes" answers were right | "હા" માંથી સાચા કેટલા | Precision is 90 percent. |
| recall | how many real cases were found | સાચા કેસમાંથી કેટલા મળ્યા | Recall is only 45 percent. |
| evaluation (eval) | measuring quality on a test set | ગુણવત્તાની ચકાસણી | Let's run the eval first. |

## Revision Schedule

Use the 1–3–7–14–30 pattern. Each session takes 20–40 minutes.

- **Day 1 (the day you finish the chapter):** Re-read the Remember This section. Say your 15-second and 60-second introductions aloud (Exercise 21.11). Re-do Exercise 21.1 without looking at the answers.
- **Day 3:** Re-read sections 21.5 and 21.7. Cover the answers and redo Exercises 21.3 and 21.10. Use the blocker formula at least once at work, even for a small issue.
- **Day 7:** Re-read sections 21.8 and 21.9. Redo Exercise 21.2 with five new comments from a real PR (yours or a colleague's). Do the stand-up routine from Exercise 21.13 every working day this week.
- **Day 14:** Re-read sections 21.3, 21.11 and 21.12. Repeat Exercise 21.12 with a different system, and Exercise 21.7 with three sentences from your own recent work. Explain precision and recall aloud to an imaginary manager in one minute.
- **Day 30:** Do the Chapter Test again without looking at the answers. Repeat the pronunciation drill (Exercise 21.15) and compare your new recording with your first one. Do the role-play in Exercise 21.14 with a new topic. Note your three weakest areas and plan one week of focused practice on them.


<div class="callout callout-tip">

**Tip:** When you finish the lessons, go to [Chapter 21 — Practice and Chapter Test](practice.md).

</div>
