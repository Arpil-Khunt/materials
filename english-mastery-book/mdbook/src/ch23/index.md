# Chapter 23: Workplace Writing

## Learning Objectives

By the end of this chapter, you will be able to:

- Write emails and messages that put the purpose first, use short paragraphs, and make specific requests with clear deadlines.
- Choose between formal, neutral and informal language for different readers.
- Write good subject lines, greetings and closings.
- Use more than ten ready-made email templates for common work situations.
- Use Slack and Microsoft Teams politely and efficiently.
- Write weekly status updates, meeting summaries and action items with owners and dates.
- Ask for help in writing in a way that gets fast, useful answers.
- Give and receive feedback in writing.
- Write clear bug reports and short README-style documentation.
- Recognise common Indian English expressions that may confuse international readers, and use widely understood alternatives.
- Check your writing with a practical punctuation and style checklist.

## Why This Matters

In a software company, you probably write more than you speak: emails, Slack messages, Jira tickets, pull request descriptions, status updates and documentation. With clients in the US and UK, your writing is often the **first and most frequent impression** they have of you. A clear, polite email builds trust before you ever meet.

Writing has one big advantage over speaking: **you have time**. You can think, check and improve before you press Send. That makes writing the best place to build confidence. Many learners find that once their writing becomes clear, their speaking follows.


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Office માં આપણે બોલવા કરતાં વધુ લખીએ છીએ — email, Slack, tickets, documentation. વિદેશી clients માટે તમારું લખાણ જ તમારી પહેલી છાપ છે. લખવામાં એક મોટો ફાયદો છે: Send દબાવતાં પહેલાં વિચારવાનો અને સુધારવાનો સમય મળે છે. એટલે આત્મવિશ્વાસ વધારવા માટે લખાણ સૌથી સારી શરૂઆત છે.

</div>


## Before You Begin

Useful earlier chapters:

- **Chapter 10.13** (punctuation basics) — commas, full stops and capital letters.
- **Chapter 15.6** (expressions by register) — casual, polite and professional language.
- **Chapter 21.5 and 21.7** — bug vocabulary and the blocker formula. You will use both in writing.
- **Chapter 26** (writing from basic to advanced) — for longer pieces such as reports.

**Collect real material:** Before you start, copy three emails or messages you wrote recently into your notebook (remove private details). As you study each section, you will improve them. This makes the chapter immediately useful for your real work.

**Study plan (2 hours a day):**

1. Day 1: sections 23.1–23.3, Exercises 23.1–23.2.
2. Day 2: section 23.4 (templates), Exercise 23.3, and Exercise 23.8 part 1.
3. Day 3: sections 23.5–23.8, Exercises 23.5–23.6, Speaking Activity 23.13.
4. Day 4: sections 23.9–23.12, Exercises 23.4 and 23.7, translation and correction.
5. Day 5: the rest of Exercise 23.8, the remaining speaking activities, and the Chapter Test.

## 23.1 Principles of Clear Professional Writing

### Principle 1: Purpose first

Busy readers decide in the first two lines whether to read now, later or never. Put your **main point or request at the top**. This is sometimes called **BLUF**: Bottom Line Up Front.

Weak (purpose hidden at the end):

```
Hi Karan,

As you know, we have been working on the reporting module for the last two
sprints. There were some issues with the data from the client's old system,
and Neha and I spent some time cleaning it. Yesterday we also had a call with
the client about the format. So, could you review my PR today, because the
demo is tomorrow?
```

Strong (purpose first):

```
Hi Karan,

Could you review my reporting PR today? The client demo is tomorrow at 10 a.m.,
and it needs to be merged before then.

The PR is mostly the new export format we agreed with the client yesterday.
The data-cleaning changes are in a separate commit, so you can review them
separately.

Thanks!
Riya
```

### Principle 2: One message, one main topic

If you have three unrelated topics, consider three emails or three threads. Mixed emails get partial answers. If you must combine topics, number them.

### Principle 3: Short paragraphs and scannable structure

- Keep paragraphs to **one to three sentences**.
- Use **bullets** for lists and **numbers** for steps.
- Put important words in the first part of each line.

### Principle 4: Specific asks, specific deadlines

Vague requests get vague responses (or none). Say **who** should do **what** by **when**.

| Vague | Specific |
|---|---|
| Please check and revert. | Could you check the attached estimate and let me know by Thursday if it works for you? |
| Need access ASAP. | Could you give me read access to the production logs today? I need them to debug ticket PAY-231. |
| Please review. | Could you review the API design doc by Friday, 13 November? I've highlighted two open questions. |
| Let me know your thoughts. | Do you prefer option A or B? If I don't hear back by Wednesday, I'll go with A. |

**Dates and times:** Write dates with the month as a word, because 10/11/2026 means 10 November in India and the UK but October 11 in the US. Write "Tuesday, 10 November" or "10 Nov". Always add a **time zone** when working across countries: "4 p.m. IST (10:30 a.m. UK time)".

### Principle 5: Plain words

| Inflated | Plain |
|---|---|
| I am writing this mail to inform you that… | (Just say it.) / Quick update: … |
| at this point in time | now |
| in the event that | if |
| due to the fact that | because |
| we are in the process of migrating | we're migrating |
| kindly do the needful | could you please [the specific action]? |
| prior to | before |

### Principle 6: Read it once as the receiver

Before you send, read the message as if you were the busy receiver. Ask: Do I know what I need to do? By when? Is anything missing (an attachment, a link, a ticket number)? Is the tone friendly?


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** સારા professional લખાણના નિયમો: મુખ્ય વાત અથવા વિનંતી શરૂઆતમાં લખો; એક email માં એક મુખ્ય વિષય; ટૂંકા ફકરા; કોણે, શું, ક્યારે સુધીમાં કરવું તે સ્પષ્ટ લખો. તારીખ "10/11" ને બદલે "10 November" લખો, કારણ કે અમેરિકામાં તેનો અર્થ October 11 થાય. "Kindly do the needful" ને બદલે ચોક્કસ કામ લખો.

</div>


## 23.2 Formal, Neutral, and Informal Language

Most workplace writing today is **neutral**: polite, friendly and direct. **Formal** language is for official letters, first contact with senior people outside your company, legal or HR matters, and some very traditional clients. **Informal** language is for close teammates on chat.

| Formal | Neutral (default at work) | Informal (chat with teammates) |
|---|---|---|
| Dear Mr. Shah, | Hi Mr. Shah, / Hi Rakesh, | Hey Rakesh! |
| I would be grateful if you could… | Could you please…? | Can you…? |
| I regret to inform you that… | Unfortunately, … | Sorry, but… |
| Please find attached the report. | I've attached the report. | Report attached. |
| I would like to request a meeting. | Could we set up a meeting? | Quick call? |
| We apologise for any inconvenience caused. | Sorry for the trouble. | Sorry about that! |
| Please do not hesitate to contact me. | Let me know if you have any questions. | Shout if you need anything. |
| I look forward to hearing from you. | Looking forward to hearing from you. | Talk soon. |
| Yours sincerely, | Best regards, / Thanks, | Cheers, / Thanks! |
| Thank you for your prompt response. | Thanks for the quick reply. | Thanks! |

### Matching the reader

- **First email to a new client:** neutral, slightly formal. Follow their style after they reply.
- **Your manager:** neutral.
- **Teammates on Slack:** neutral to informal.
- **HR or legal matters:** formal or neutral-formal.
- **A message to a senior leader you don't know:** neutral-formal, very short.

**Mirror the other person.** If a US client writes "Hey Riya, quick one — can you send the logs?", you don't need to reply with "Dear Sir, Please find attached the logs as requested." Reply: "Hi Mike, sure — logs attached. Let me know if you need anything else."


<div class="callout callout-note">

**Natural vs <span class="lbl-right">Correct:</span>** "Respected Sir" and "I am writing this mail to inform you" are grammatically fine, and they are common in Indian offices. But internationally they sound very old-fashioned or overly formal. "Hi Rakesh," or "Dear Mr. Shah," with a direct first sentence sounds modern and professional.

</div>



<div class="callout callout-mistake">

**Common Mistake:** Mixing levels: <span class="lbl-wrong">Wrong:</span> *Hey Sir, kindly revert back ASAP.* Right (neutral): *Hi Mr. Shah, could you let me know by Thursday?* Choose one level and stay with it.

</div>


## 23.3 The Structure of a Professional Email

### Anatomy of an email

1. **Subject line** — what it's about, and what's needed.
2. **Greeting** — "Hi Priya,"
3. **Opening line** — the purpose (or a very short friendly line, then the purpose).
4. **Body** — the details, in short paragraphs or bullets.
5. **The ask** — what you need, from whom, by when (often also in the first lines).
6. **Closing line** — "Thanks!" / "Let me know if you have any questions."
7. **Sign-off and name** — "Best regards, Riya"
8. **Signature** — name, role, company, phone (set it up once).

### Subject lines

A good subject line tells the reader **the topic** and **the action** before they open the email.

| Weak | Strong |
|---|---|
| Hi | Request: staging DB access for ticket PAY-231 |
| Urgent!!! | Action needed by 3 p.m.: approve hotfix for login bug |
| Regarding project | Sprint 14 summary – Acme dashboard |
| Doubt | Question about the export file format |
| Leave | Leave request: 16–18 November |
| Meeting | Can we meet Thursday to review the API design? |
| Update | Weekly update – 30 Oct: search feature on track |
| FYI | FYI: AWS maintenance this Saturday, 2–4 a.m. IST |

Common prefixes: **Request:**, **Action needed:**, **FYI:** (for your information — no action), **Reminder:**, **Update:**, **Question:**, **[Resolved]**.

### Greetings

| Situation | Greeting |
|---|---|
| Colleague or client you know | Hi Priya, |
| Group | Hi team, / Hi all, / Hi everyone, |
| Someone senior you don't know (neutral-formal) | Dear Ms. Desai, / Hello Ms. Desai, |
| Unknown person, formal (rare) | Dear Sir or Madam, / Dear Hiring Team, |
| Replying in a fast thread | Hi Priya, — or just the name: "Priya — …" |

Notes:

- Put a **comma** after the name and start the next line with a capital letter.
- Use **first names** with people who use yours, including most US and UK clients. If unsure, start with "Hi Mr. Shah," and switch when they sign with their first name.
- "Dear Sir/Madam" is very impersonal. If you can find the person's name, use it. For a team, use the team name: "Dear Support Team,".
- Avoid "Hi Sir" or "Hello Ma'am" in writing to international colleagues; it sounds unusual. Use their name.

### Opening lines

- Purpose first: "I'm writing to ask about…" / "Quick question about…" / "Following up on yesterday's call, …"
- A short friendly line is fine, especially with clients: "I hope you had a good weekend." Then go straight to the point.
- "Hope this email finds you well" is acceptable but overused. Use it occasionally, not in every email.

### Closings and sign-offs

| Closing line | When |
|---|---|
| Thanks! / Thanks in advance. | When you've asked for something |
| Let me know if you have any questions. | After explaining something |
| Happy to discuss on a call if that's easier. | When the topic is complex |
| Looking forward to your feedback. | After sharing a document |

| Sign-off | Tone |
|---|---|
| Best regards, / Kind regards, | Neutral, safe for everyone |
| Best, / Thanks, | Neutral, slightly informal |
| Regards, | Neutral, a bit cool |
| Yours sincerely, | Formal letters |
| Cheers, | Informal, common in the UK and Australia |

### To, CC, BCC and Reply All

- **To:** the people who need to act.
- **CC:** people who need to know but not act.
- **BCC:** hidden recipients — use rarely, e.g. a large external list.
- **Reply All:** only if everyone needs your reply. "Thanks!" to 40 people is not needed.
- If you move someone from To to BCC (e.g. after an introduction), say so: "Moving Sameer to BCC to save his inbox."

### A complete model email

```
Subject: Request: decision on export format by Thursday

Hi Sarah,

Could you confirm which export format you'd like for the monthly report by
Thursday, 12 November? We need to know before we start development on Friday.

We have two options:
1. CSV – simple, opens in Excel, but no formatting.
2. Excel (.xlsx) – supports formatting and multiple sheets, but takes about
   two extra days to build.

Our recommendation is CSV for this release, and Excel in the next one if
your team needs it.

Happy to discuss on a call if that's easier.

Best regards,
Riya Desai
Senior Software Engineer, Finlytics
```


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Subject line માં વિષય અને શું કરવાનું છે તે બંને લખો — "Hi" કે "Urgent!!!" નહીં. Greeting માં નામ વાપરો: "Hi Priya,". "Respected Sir" કે "Hi Sir" આંતરરાષ્ટ્રીય સ્તરે અસામાન્ય લાગે છે. અંતમાં "Best regards," સૌથી સલામત છે. "Reply All" ત્યારે જ કરો જ્યારે દરેકને તમારો જવાબ જરૂરી હોય.

</div>


## 23.4 Email Templates for Common Situations

Use these templates as starting points. Change the details, keep the structure. Words in square brackets are for you to replace.

### Template 1: Making a request

```
Subject: Request: [what you need] by [date]

Hi [Name],

Could you [specific action] by [day, date]? [One sentence: why it's needed.]

[Optional: details, links, ticket number.]

Thanks in advance!
[Your name]
```

**Model:**

```
Subject: Request: read access to production logs by Wednesday

Hi Dev,

Could you give me read access to the production logs in CloudWatch by
Wednesday? I need it to investigate ticket PAY-231 (duplicate payment
emails), which the client has marked high priority.

Read-only access to the payments service log group is enough.

Thanks in advance!
Hetal
```

### Template 2: Following up (no reply yet)

```
Subject: Re: [original subject]

Hi [Name],

Just following up on my email below about [topic]. [Restate the ask in one
sentence, with the date.]

[Optional: offer an easier option, e.g. a short call.]

Thanks,
[Your name]
```

**Model:**

```
Subject: Re: Request: read access to production logs by Wednesday

Hi Dev,

Just following up on my request below. Would you be able to give me read
access to the payments log group today? The client is asking for an update
on PAY-231 tomorrow morning.

If it's easier, I'm happy to jump on a five-minute call.

Thanks,
Hetal
```


<div class="callout callout-tip">

**Tip:** Follow up on the same thread (reply to your own email), so the reader sees the history. Avoid "Gentle reminder!!" with exclamation marks — "Just following up" is friendly and clear.

</div>


### Template 3: Reminder (for a deadline or event)

```
Subject: Reminder: [event or task] – [date/time]

Hi [Name or team],

A quick reminder that [event/task] is on [day, date, time with time zone].

[What people need to do or bring.]

Thanks,
[Your name]
```

**Model:**

```
Subject: Reminder: code freeze on Friday, 13 November at 6 p.m. IST

Hi team,

A quick reminder that the code freeze for the 3.2 release is this Friday,
13 November, at 6 p.m. IST.

Please make sure your PRs are reviewed and merged before then. Anything
after the freeze will go into 3.3, unless it's a critical fix.

Thanks,
Meera
```

### Template 4: Apologising for a delay

Apologise once, explain briefly (no long excuses), give the new date, and say what you're doing to prevent it.

```
Subject: Update: [deliverable] – new date [date]

Hi [Name],

I'm sorry for the delay on [deliverable]. [One-sentence honest reason.]

The new delivery date is [date]. [What will be ready, and anything you can
deliver earlier.]

[Optional: what you're changing to avoid this in future.]

Best regards,
[Your name]
```

**Model:**

```
Subject: Update: invoice export – new date Tuesday, 17 November

Hi Sarah,

I'm sorry for the delay on the invoice export. While testing with your
production data, we found invoices with multiple currencies, which our
current design doesn't handle correctly.

The new delivery date is Tuesday, 17 November. The single-currency export
is ready now, and we can share it on staging today if that's useful.

To avoid surprises like this, we'll test with a copy of production data
earlier in future sprints.

Best regards,
Riya
```

### Template 5: Leave request

```
Subject: Leave request: [dates]

Hi [Manager's name],

I'd like to request leave from [start date] to [end date] ([number] working
days) for [short reason — optional].

[Handover plan: who covers what; status of your work.]

Please let me know if this works.

Thanks,
[Your name]
```

**Model:**

```
Subject: Leave request: 16–18 November

Hi Meera,

I'd like to request leave from Monday, 16 November to Wednesday, 18 November
(3 working days) for a family function in Surat.

Before I go, I'll finish the refund API and hand over the open review on
the search PR to Parth. I'll leave notes in both tickets. I'll be reachable
on my phone for anything urgent.

Please let me know if this works.

Thanks,
Krupa
```


<div class="callout callout-indian">

**Indian English Note:** "I am out of station" (meaning "I am travelling / not in town") is common in India but unusual internationally. Use "I'll be travelling" or "I'll be out of town". Also, "I want leave" can sound too direct; "I'd like to request leave" is polite and natural.

</div>


### Template 6: Introducing yourself (new joiner or new contact)

```
Subject: Introduction – [your name], [role] on [team/project]

Hi [Name or team],

I'm [name], and I've just joined [team/project] as a [role]. I'll be
working on [main area].

[One or two lines: relevant background.]

[What you'd like from them, e.g. a short call, or "I look forward to
working with you."]

Best regards,
[Your name]
```

**Model:**

```
Subject: Introduction – Parth Joshi, backend developer on the Acme project

Hi Sarah and team,

I'm Parth, and I've just joined the Acme project as a backend developer.
I'll be working mainly on the reporting APIs, taking over from Karan, who
is moving to another project next month.

I've worked with FastAPI and PostgreSQL for about three years, mostly on
reporting and data-heavy features.

Would you have 20 minutes this week for a quick introduction call? I'd love
to hear what matters most to your team in the reports.

Best regards,
Parth
```

### Template 7: Escalation (politely raising a problem to a higher level)

An escalation should be **factual, calm and solution-focused** — never emotional or blaming.

```
Subject: Escalation: [issue] – [impact] – decision needed by [date]

Hi [Name],

I'd like to escalate [issue], as it's now affecting [impact].

Background:
- [Fact 1, with date]
- [Fact 2, with date]
- [What has been tried]

What we need: [specific decision or help] by [date].

Happy to discuss on a call.

Best regards,
[Your name]
```

**Model:**

```
Subject: Escalation: client API credentials – release at risk – help needed by Wednesday

Hi Sameer,

I'd like to escalate the delay in getting API credentials from the client,
as it now puts the 20 November release at risk.

Background:
- We first requested the credentials on 2 November (email to Mike).
- We followed up on 5 and 9 November, and raised it on the weekly call
  on 6 November.
- Without the credentials, we can't test the integration, which needs
  about four working days.

What we need: could you raise this with the client's project sponsor, so
we get the credentials by Wednesday, 11 November? If that's not possible,
we'd suggest moving the integration to the next release.

Happy to discuss on a call.

Best regards,
Hetal
```

### Template 8: Declining politely

Thank them, decline clearly, give a short reason (optional), and offer an alternative if possible.

```
Subject: Re: [original subject]

Hi [Name],

Thanks for thinking of me for [request]. Unfortunately, I won't be able to
[do it] because [brief reason].

[Alternative: someone else, a later date, or a smaller version.]

[Friendly close.]
[Your name]
```

**Model:**

```
Subject: Re: Help with the mobile release this weekend?

Hi Rohan,

Thanks for thinking of me for the weekend release. Unfortunately, I won't
be able to join this Saturday, as I have a family commitment I can't move.

I could help with the pre-release testing on Friday evening, though, or
be the backup for next weekend's release. Neha also knows the mobile
pipeline well, if you need someone on Saturday.

Hope it goes smoothly!
Anjali
```

### Template 9: Sharing a document

```
Subject: [Document name] for your review – feedback by [date]

Hi [Name],

I've shared [document] with you: [link].

It covers [one-line summary]. I'd especially like your feedback on
[specific sections or questions].

Could you add your comments by [date]?

Thanks,
[Your name]
```

**Model:**

```
Subject: Search redesign proposal for your review – feedback by Monday

Hi Meera and Rohan,

I've shared the search redesign proposal with you: [link].

It compares three options for improving search relevance and recommends
hybrid search with reranking. I'd especially like your feedback on the cost
estimate in section 4 and the rollout plan in section 5.

Could you add your comments in the doc by Monday, 16 November?

Thanks,
Dev
```

### Template 10: Client update

```
Subject: [Project] update – [date]: [one-line status]

Hi [Name],

Here's a quick update on [project].

Done this week:
- [Item]
- [Item]

Next week:
- [Item]

Risks / decisions needed:
- [Item, with the date you need a decision]

Please let me know if you have any questions.

Best regards,
[Your name]
```

**Model:**

```
Subject: Acme dashboard update – 30 Oct: on track for 20 Nov release

Hi Sarah,

Here's this week's update on the Acme dashboard.

Done this week:
- Store comparison report is live on staging.
- Dashboard load time for large stores is down from about 8 s to under 2 s.

Next week:
- Invoice export (single currency).
- Accessibility fixes from your team's review.

Decision needed:
- Export format (CSV or Excel). Could you confirm by Thursday, 5 November?

Please let me know if you have any questions.

Best regards,
Riya
```

### Template 11: Requesting a meeting

```
Subject: [Duration]-minute call to discuss [topic]?

Hi [Name],

Could we have a [duration]-minute call to [purpose]? [Why it's better on a
call than by email — optional.]

I'm free [two or three time options with time zone]. Or feel free to
suggest another time.

Thanks,
[Your name]
```

**Model:**

```
Subject: 30-minute call to agree the API changes?

Hi Mike,

Could we have a 30-minute call to agree the changes to the orders API? There
are a few trade-offs that will be quicker to discuss than to write.

I'm free on Tuesday or Wednesday between 7:30 and 10 p.m. IST (9 a.m. to
11:30 a.m. Eastern Time). Or feel free to suggest another time.

Thanks,
Karan
```

### Template 12: Out-of-office auto-reply

```
Subject: Out of office: [dates]

Hi,

Thanks for your email. I'm out of the office from [date] to [date], with
limited access to email.

For urgent matters about [project], please contact [name] at [email].
Otherwise, I'll reply when I'm back on [date].

Best regards,
[Your name]
```


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** આ templates નો ઉપયોગ "માળખા" તરીકે કરો — માળખું એ જ રાખો, વિગતો બદલો. મોડું થાય તો એક જ વાર માફી માગો, ટૂંકું કારણ આપો, નવી તારીખ આપો. Escalation માં ગુસ્સો કે દોષારોપણ નહીં, ફક્ત તથ્યો, તારીખો અને જરૂરી નિર્ણય લખો. ના પાડતી વખતે આભાર, સ્પષ્ટ ના, અને શક્ય હોય તો વિકલ્પ આપો.

</div>


## 23.5 Slack and Teams Messages

Chat tools feel informal, but they are still professional writing. The rules are simple: **be complete, be considerate of people's time, and keep conversations organised**.

### Don't send "Hi" alone

Many people send "Hi" or "Hi, are you there?" and wait for a reply before asking the real question. The other person sees a notification, stops their work, replies "Hi", and then waits again. If they're in another time zone, you might lose a whole day.

**Less effective:**

```
10:02  Riya: Hi
10:02  Riya: Are you free?
(no reply — Dev is in a meeting)
11:15  Dev: Hi, yes?
11:40  Riya: I wanted to ask about the staging deployment
```

**Better — greeting and question in one message:**

```
10:02  Riya: Hi Dev, quick question: my staging deployment fails at the
       Helm step with "forbidden: namespace staging". Did anything change in
       the permissions recently? Full log is in the thread. No rush — any
       time today is fine.
```

Now Dev can answer whenever he's free, in one step.

### Use threads

- Reply **in the thread**, not as a new message in the channel. It keeps the channel readable.
- Put long logs or details **in the thread**, with a one-line summary in the main message.
- If a thread gets long and decisions are made, post a short summary at the end: "Summary: we're rolling back and will retry tomorrow at 10."

### Channel or direct message?

- **Use channels** for work questions. Others can help, and others with the same question can find the answer later.
- **Use direct messages** for personal topics, feedback, or anything sensitive.
- Before asking, **search** the channel — the answer may already be there.

### Mentions and notifications

- Use **@name** when you need a specific person's attention.
- Use **@here** or **@channel** only for urgent things that truly affect everyone. Waking up 80 people for "Who has the Wi-Fi password?" is not appreciated.
- Remember time zones: a message at 10 p.m. IST is 4:30 p.m. in London — but 11:30 a.m. in New York, during their morning.

### Status and availability

Set your status so people know when to expect a reply:

- "In client calls until 4 p.m. IST"
- "On leave until Monday, 16 Nov — contact Parth for urgent issues"
- "Focus time — will reply after 3 p.m."
- "Working from Surat this week (IST)"

### Tone in short messages

Text has no voice, so short replies can sound cold or angry.

| Can sound cold | Warmer |
|---|---|
| ok. | Sounds good, thanks! |
| ? | Sorry, I didn't follow — could you explain a bit more? |
| Why is this not done? | Hi Karan, any update on the export? The client asked about it this morning. |
| Noted. | Got it, thanks — I'll update the ticket. |
| Do it today. | Could you take a look today? It's blocking the release. |
| URGENT | Urgent: checkout is failing in production — can someone from payments join the call? |

**Reactions:** Instead of writing "ok" or "thanks", many teams use a reaction (for example a tick or a thumbs-up) to show "seen" or "done". Check what your team does.

### Useful chat phrases

- "Quick question: …"
- "No rush — whenever you get a chance."
- "Just a heads-up: …"
- "Looping in @Meera, who knows this area."
- "Following up on this — any update?"
- "Moving this to a thread to keep the channel clean."
- "Can we take this to a quick call? It might be faster."
- "Done — thanks for flagging!"

### One message, not five

**Less effective:**

```
Karan: hey
Karan: the build
Karan: is failing
Karan: on main
Karan: anyone?
```

**<span class="lbl-right">Better:</span>**

```
Karan: The build on main is failing at the test step since the last merge
       (about 20 minutes ago). Is anyone already looking at it? If not,
       I'll start investigating.
```


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Slack/Teams પર ફક્ત "Hi" લખીને જવાબની રાહ ન જુઓ — greeting અને આખો પ્રશ્ન એક જ message માં લખો. જવાબ thread માં આપો. કામના પ્રશ્નો channel માં પૂછો, જેથી બીજાને પણ મદદ મળે. "ok." કે "?" જેવા ટૂંકા જવાબ ઠંડા કે ગુસ્સાવાળા લાગી શકે; "Sounds good, thanks!" લખો. તમારું status (meeting, leave) update રાખો.

</div>


## 23.6 Status Updates

A status update answers one question for the reader: **"Do I need to worry or act?"** Lead with the overall status, then the details.

### Daily async update (for teams that post written stand-ups)

```
Yesterday: Finished the refund API (PR #482, in review).
Today: Address review comments; start webhook retries.
Blockers: None.
```

```
Yesterday: Tested checkout on Android; logged 3 bugs (1 crash on Android 11).
Today: Retest fixes; start regression suite for Friday's release.
Blockers: Need an Android 11 test device — @Dev, do we have one?
```

### Weekly status update

Many teams and clients use a **RAG status**: **Red** (serious problem; help needed), **Amber** (some risk; watching closely), **Green** (on track). Note: this "RAG" is not the same as retrieval-augmented generation in AI (section 21.12) — the context makes it clear.

**Template:**

```
Subject: [Project] weekly status – [date] – [Green/Amber/Red]

Summary: [One or two sentences: overall status and the most important point.]

Done this week:
- ...

In progress:
- ...

Next week:
- ...

Risks and blockers:
- [Risk] – [impact] – [what we're doing / what we need]

Decisions needed:
- [Decision] – by [date] – from [person]
```

**Model:**

```
Subject: Claims Assistant weekly status – 30 Oct – Amber

Summary: The pilot is on track for 20 November, but retrieval quality for
scanned documents is below target. We need a decision on OCR by Wednesday.

Done this week:
- Ingestion pipeline handles PDFs and Word files (about 4,000 documents
  processed).
- Evaluation set of 300 questions agreed with the claims team.

In progress:
- Answer citations (80% done).
- Load testing for 50 concurrent users.

Next week:
- Finish citations and run the full evaluation.
- Security review with your IT team (Thursday).

Risks and blockers:
- Scanned documents: answer accuracy is 64% vs 85% for digital documents.
  We recommend a better OCR service (about 2 extra days of work).

Decisions needed:
- Approve the OCR change – by Wednesday, 4 November – Sarah.
```

### Tips for status updates

- **Lead with the status.** Don't make people read to the end to find out there's a problem.
- **Be honest about Amber and Red.** A surprise Red in the last week damages trust more than an early Amber.
- **Use numbers** where possible: "80% done", "3 of 5 screens", "4,000 documents".
- **Keep the same format every week**, so readers know where to look.
- **Link** to tickets and documents instead of copying long details.


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Status update વાંચનાર એક જ વાત જાણવા માંગે છે: "મારે ચિંતા કરવાની કે કંઈ કરવાની જરૂર છે?" એટલે શરૂઆતમાં જ overall status (Green/Amber/Red) અને મુખ્ય મુદ્દો લખો. જોખમ દેખાય તો વહેલું Amber કહો — છેલ્લી ઘડીએ Red થવા કરતાં એ વધુ સારું છે. દર અઠવાડિયે એક જ format વાપરો.

</div>


## 23.7 Meeting Summaries and Action Items

After an important meeting, someone should send a short summary — ideally **within 24 hours**. If no one does it, **you** do it. It's an easy way to be seen as organised and reliable.

### The structure

1. **Purpose, date and attendees** (one line each).
2. **Decisions** — what was agreed.
3. **Action items** — each with an **owner** and a **due date**.
4. **Open questions** — what is still undecided.
5. **Next meeting** — if there is one.

### Writing action items

Format: **[Owner] to [verb] [what] by [date].**

| Weak action item | Strong action item |
|---|---|
| Look into the API issue. | Karan to find the root cause of the 502 errors by Wed, 4 Nov. |
| Design to be shared. | Krupa to share the final error-state designs by Fri, 6 Nov. |
| Follow up with client. | Priya to email Mike about the API credentials today. |
| Testing. | Neha to run the regression suite on staging by Mon, 9 Nov. |

Use a verb, one owner (not "team"), and a date. "Team to look into it" usually means nobody will.

### Model meeting summary

```
Subject: Summary: Claims Assistant – OCR decision meeting, 3 Nov

Hi all,

Thanks for your time today. Here's a quick summary. Please reply if I've
missed anything.

Attendees: Sarah, Mike (client); Meera, Rohan, Hetal (Finlytics)

Decisions:
1. We'll switch to the new OCR service for scanned documents.
2. The pilot date stays at 20 November.
3. Digital and scanned documents will be evaluated separately.

Action items:
- Rohan to integrate the new OCR service on staging by Fri, 6 Nov.
- Hetal to re-run the evaluation and share results by Tue, 10 Nov.
- Mike to confirm the OCR vendor is approved by their IT team by Thu, 5 Nov.
- Meera to update the project plan and share it by Wed, 4 Nov.

Open questions:
- Do we need to support handwritten notes in the pilot? (Sarah to check
  with the claims team.)

Next meeting: Tuesday, 10 November, 7:30 p.m. IST / 2 p.m. UK time.

Best regards,
Meera
```

Useful phrases:

- "Thanks, everyone, for your time today. Here's a quick summary."
- "Please reply if I've missed or misunderstood anything."
- "As agreed, …" / "We decided to…"
- "Still open: …"


<div class="callout callout-pro">

**Professional Tip:** Writing the meeting summary gives you quiet influence. The person who writes the decisions down often shapes how everyone remembers them. Write accurately and neutrally — never add decisions that weren't actually made.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Meeting પછી 24 કલાકમાં ટૂંકો summary મોકલો: નિર્ણયો, action items (દરેક માટે એક વ્યક્તિ અને તારીખ), અને બાકી રહેલા પ્રશ્નો. Action item નું format: "[વ્યક્તિ] to [ક્રિયા] [શું] by [તારીખ]". "Team will check" જેવું ન લખો — ત્યારે કોઈ કરતું નથી.

</div>


## 23.8 Asking for Help in Writing

A good help request gets a fast, useful answer. A vague one gets "Can you share more details?" — and you lose hours.

### The structure

1. **Context:** what you're working on.
2. **Goal:** what you're trying to achieve (the real goal, not just your current attempt).
3. **What you tried:** so people don't suggest the same things.
4. **Exact error or result:** copy the message; don't describe it from memory.
5. **Specific question.**
6. **Urgency:** "No rush" or "This is blocking the release".

### Less effective vs better

**Less effective:**

```
Hi, Docker not working. Please help.
```

**<span class="lbl-right">Better:</span>**

```
Hi team, I'm setting up the payments service locally for the first time
(following the README), and I'm stuck at the Docker step.

Goal: run the service and its Postgres container with docker compose up.

What I tried:
- Restarted Docker Desktop.
- Removed old containers and volumes, then ran it again.

Error:
  Error response from daemon: port 5432 is already allocated

Question: should I stop my local Postgres, or is there a way to change the
port in our compose file? Not urgent — I'm reading the code meanwhile.
```

### Describe the goal, not only your attempt

Sometimes people ask about their **attempted solution** instead of their **real goal**, and get an answer that doesn't help. This is sometimes called the "XY problem".

- Less effective: "How do I get the last three characters of a filename in Python?"
- <span class="lbl-right">Better:</span> "I need to check whether an uploaded file is a PDF. I was going to check the last three characters of the filename — is there a better way?" (Someone can now suggest checking the file's actual type, which is safer.)

### Close the loop

When your problem is solved, **reply in the same thread**:

"Update: that worked! The problem was my local Postgres using port 5432. I stopped it, and the containers start fine now. Thanks, Dev! I've also added a note to the README."

This helps the next person with the same problem and shows respect for the people who helped.


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** લખીને મદદ માંગો ત્યારે: તમે શું કરી રહ્યા છો, તમારો ખરો હેતુ શું છે, શું try કર્યું, ચોક્કસ error (copy કરીને), અને ચોક્કસ પ્રશ્ન — આટલું લખો. સમસ્યા ઉકલી જાય પછી એ જ thread માં "Update: that worked!" લખીને જણાવો કે ઉકેલ શું હતો; એથી બીજાને પણ મદદ મળે.

</div>


## 23.9 Giving and Receiving Feedback in Writing

### Giving positive feedback

Specific praise is far more valuable than "Good job". Use **Situation – Behaviour – Impact (SBI)**:

- **Situation:** when and where.
- **Behaviour:** what the person did (observable).
- **Impact:** the effect it had.

**Model:**

```
Hi Neha,

I wanted to say thank you for the test plan you wrote for the checkout
release. The edge-case section caught two bugs — the expired-card case and
the double-click on "Pay" — that would have reached customers otherwise.
It made the release much calmer for everyone.

Thanks!
Meera
```

### Giving constructive feedback

Written constructive feedback can easily feel harsh. Rules:

- **Prefer speaking for difficult feedback.** Use writing for small, specific points, or to follow up a conversation.
- **Be private**, not in a group channel.
- **Be specific** and about the **work**, not the person.
- **Explain the impact** and **suggest** a change.
- **Assume good intent.**

**Less effective:**

```
Your PRs never have descriptions. Very hard to review. Please fix.
```

**<span class="lbl-right">Better:</span>**

```
Hi Parth, a small suggestion about PRs. The last few didn't have a
description, so reviewers had to read the whole diff to understand the
purpose, and reviews took longer. Could you add a short "what / why / how
to test" section? There's a template in the repo. Happy to show you an
example if that helps.
```

### Feedback on documents and designs

- "This section is very clear — the diagram really helps."
- "Suggest rewording to: '…' — it's a bit shorter."
- "Could we add an example here? I wasn't sure how this works with multiple currencies."
- "Question: is this estimate for one developer or two?"
- "Minor: typo in the second paragraph."

### Receiving feedback in writing

Thank, clarify if needed, act, and follow up. Avoid long defensive explanations.

| Defensive | Professional |
|---|---|
| I didn't add descriptions because nobody told me. | Thanks for pointing that out — I'll use the template from now on. |
| This is how we always did it in my last team. | Good point. In my last team we did it differently, but I see why it matters here. I'll change it. |
| (no reply) | Thanks for the feedback, Meera — that's really helpful. |
| I don't agree with anything you said. | Thanks for the feedback. I agree with the first point. On the second, could we talk briefly? I'd like to understand it better. |


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** પ્રશંસા કરો ત્યારે ચોક્કસ રહો: ક્યારે, શું કર્યું, અને તેની શું અસર થઈ (SBI). સુધારા માટેનો feedback ખાનગીમાં, કામ વિશે, કારણ અને સૂચન સાથે આપો — વ્યક્તિ પર ટીકા નહીં. અઘરો feedback લખવા કરતાં રૂબરૂ કે call પર કહેવો વધુ સારો. Feedback મળે ત્યારે "Thanks for pointing that out" કહો; બચાવમાં લાંબી દલીલ ન કરો.

</div>


## 23.10 Writing Bug Reports and Short Documentation

### The bug report template

```
Title: [Area] [What goes wrong] when [condition]

Environment:
- App/version:
- Environment: (production / staging / local)
- Browser/device/OS:
- User/account (if relevant, no passwords):

Steps to reproduce:
1.
2.
3.

Expected result:

Actual result:

Frequency: (always / sometimes – about X in Y / once)

Impact: (who is affected, how badly)

Logs / screenshots:

Notes: (workaround, when it started, related tickets)
```

### Weak and strong bug reports

**Weak:**

```
Title: Upload not working

Upload is not working. Please check urgently.
```

**Strong:**

```
Title: [Documents] Upload fails with "Network error" for PDFs over 10 MB

Environment:
- App version: 3.1.4
- Environment: staging
- Browser: Chrome 130 on Windows 11 (also seen on Safari 18)

Steps to reproduce:
1. Log in as a claims user.
2. Open any claim and click "Upload document".
3. Select a PDF larger than 10 MB (example file attached).

Expected result:
The file uploads and appears in the document list.

Actual result:
After about 30 seconds, the progress bar stops at 90% and the message
"Network error. Please try again." appears. The file is not saved.

Frequency: Always for files over 10 MB. Files under 10 MB work.

Impact: Claims users can't upload large scanned reports; about 15% of
documents in the pilot are over 10 MB.

Logs: API returns 413 Request Entity Too Large (see attached HAR file).

Notes: Possibly the nginx upload limit. Started after the 3.1.4 deploy on
2 Nov. Workaround: split the PDF into smaller files.
```

**Writing tips:**

- **Title:** area + what goes wrong + condition. Someone should understand the bug from the title alone.
- **Steps:** numbered, one action per step, starting from a clear point ("Log in as…").
- **Expected vs actual:** always both. "It doesn't work" is not an actual result.
- **Facts, not blame:** "The API returns 413", not "Backend team broke uploads again".

### Short documentation: a README template

```
# [Project name]

One-sentence description of what this service does.

## What it does
- [Main responsibility 1]
- [Main responsibility 2]

## Requirements
- Python 3.12, Docker, access to [resource]

## Setup
1. Clone the repository.
2. Copy .env.example to .env and fill in the values.
3. Run: docker compose up

## Running tests
Run: pytest

## Configuration
| Variable | Description | Default |
(list the key settings)

## Troubleshooting
- Port 5432 already in use: stop your local Postgres, or change DB_PORT in .env.

## Owners
[Team name], #[channel-name]
```

**Documentation style:**

- Use the **imperative** for instructions: "Run the tests", "Copy the file" (not "You should run" or "The tests are to be run").
- **One action per step.**
- Put commands in code blocks so people can copy them.
- Explain **why** where it isn't obvious: "Use a separate database for tests, because the tests delete data."
- Keep it **up to date** — an outdated README is worse than a short one.

### Commit messages

- Use the **imperative** and keep the first line short (about 50 characters): "Fix duplicate reminder emails", "Add retry to payment webhook".
- Add a blank line and a short explanation if needed: why the change was made.
- Avoid: "changes", "fixed bug", "final", "final2", "updated code".


<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** Bug report માં title (કયો ભાગ + શું ખોટું થાય છે + ક્યારે), environment, steps to reproduce, expected result અને actual result જરૂર લખો. "Not working" પૂરતું નથી. Documentation માં આદેશાર્થ (imperative) વાપરો: "Run the tests", "Copy the file" — દરેક step માં એક જ ક્રિયા.

</div>


## 23.11 Indian English Expressions in Professional Writing

Indian English is a real, rich variety of English, used by hundreds of millions of people. Inside Indian teams, the expressions below are perfectly understood and often feel natural. The issue is only that **international colleagues and clients may find some of them unclear, old-fashioned or unexpectedly strong**. When you write to an international reader, choose the more widely understood alternative. When you write to Indian colleagues, either is fine.

| Expression | Usual meaning in India | More widely understood |
|---|---|---|
| Please do the needful. | Please do what is required. | Could you please [specific action]? |
| Kindly revert. | Please reply. | Could you let me know by [date]? |
| Revert back to me. | Reply to me. | Get back to me. / Reply. |
| Can we prepone the meeting? | Move it earlier. | Can we move the meeting earlier? / bring it forward? |
| PFA. | Please find attached. | I've attached… / Attached is… |
| Please check the same. | Please check it. | Please check it. / Please check the report. |
| I have a doubt. | I have a question. | I have a question about… |
| At the earliest. | As soon as possible. | By [specific date or time]. |
| I am out of station. | I'm travelling. | I'm travelling / out of town. |
| Do it today itself. | Today (emphasis). | Could you do it today? |
| Updation of records | Updating | Updating the records / the update |
| Please intimate me. | Please inform me. | Please let me know. |
| Let's discuss about this. | Discuss this. | Let's discuss this. / talk about this |
| Respected Sir, | Formal greeting. | Dear Mr. Shah, / Hi Rakesh, |
| I passed out in 2022. | I graduated. | I graduated in 2022. |
| What is your good name? | What is your name? | May I have your name? |

### Notes on some expressions

- **"As discussed"** is fine everywhere. It's clearer with a reference: "As discussed on Tuesday's call, …".
- **"Revert"** in international English usually means "go back to an earlier state" — developers know "revert a commit"! So "I'll revert" might confuse a developer reader: will you reply, or undo the change?
- **"Kindly"** is polite in India, but in some international contexts it can sound a little formal or even slightly impatient. "Could you please…" is a safe choice.
- **"Do the needful"** hides the actual request. Writing the specific action is clearer for every reader, Indian or international.
- **"Same"** used as a pronoun ("We received your file and will process the same") is common in Indian business English. Internationally, "it" is more natural.

### A full rewrite

**Before (clear to many Indian colleagues, less clear internationally):**

```
Respected Sir,

PFA the updated estimate as discussed. Kindly go through the same and
revert back at the earliest. Also, can we prepone tomorrow's call to 4 pm?
Please do the needful.

Thanks and regards,
Jignesh
```

**After (widely understood):**

```
Hi Mike,

As we discussed on Monday, I've attached the updated estimate. Could you
review it and let me know by Wednesday if it works for you?

Also, could we move tomorrow's call earlier, to 4 p.m. IST (10:30 a.m. UK
time)?

Thanks,
Jignesh
```


<div class="callout callout-indian">

**Indian English Note:** You are not "wrong" when you use Indian English. You are choosing a style. The skill is **switching**: using what's natural with your Indian teammates, and what's clearest for your reader in London, Texas or Sydney.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** "Do the needful", "kindly revert", "prepone", "PFA" જેવા શબ્દો ભારતીય અંગ્રેજીમાં સામાન્ય છે અને ખોટા નથી. પણ વિદેશી વાચકને તે અસ્પષ્ટ લાગી શકે છે. એટલે વિદેશી client ને લખો ત્યારે વધુ વ્યાપક રીતે સમજાય તેવા વિકલ્પો વાપરો: "Could you let me know by Wednesday?", "move the meeting earlier", "I've attached". ખાસ કરીને developers માટે "revert" નો અર્થ "commit પાછું લેવું" પણ થાય છે.

</div>


## 23.12 Punctuation and Style Checklist for Work

Use this checklist before you send anything important. After a few weeks, it will become automatic.

### Purpose and structure

- The purpose or request is in the first two lines.
- The ask says who, what and by when — with a date and, if needed, a time zone.
- Paragraphs are one to three sentences. Lists use bullets; steps use numbers.
- The subject line says the topic and the action.

### Tone

- The greeting uses the person's name: "Hi Priya,".
- "Please", "Could you" and "Thanks" are used naturally — not "kindly" in every line.
- No ALL CAPITALS for emphasis (it reads like shouting).
- At most one exclamation mark — and never "!!!" or "??".
- Nothing you'd be uncomfortable seeing forwarded to the client or your manager.

### Punctuation

| Problem | Wrong | Right |
|---|---|---|
| Space before punctuation | Hi Priya , can you check ? | Hi Priya, can you check? |
| No space after a comma | Thanks,I'll check. | Thanks, I'll check. |
| it's vs its | The API and it's endpoints | The API and its endpoints (its = possessive; it's = it is) |
| Missing apostrophe | dont, cant, Ive | don't, can't, I've |
| Lower-case "i" | i will send it | I will send it |
| Too many dots | Let me check..... | Let me check. |
| Comma splice | The build failed, I'm checking. | The build failed. I'm checking. / The build failed, so I'm checking. |
| Capitals for every important word | Please Review The Attached Document | Please review the attached document. |

### Language

- No chat short forms with clients: "pls", "u", "thx", "plz", "r" → please, you, thanks, are.
- Acronyms explained the first time for non-technical readers: "UAT (user acceptance testing)".
- Consistent spelling: British or American — follow the client's style ("colour/color", "organise/organize").
- Dates written clearly: "Tuesday, 10 November", not "10/11".
- Numbers: write "3 days" or "three days" consistently; use digits for technical values ("250 ms").

### Final check

- Attachment really attached? Link opens for the receiver (sharing permissions)?
- Correct recipients in To and CC? Is Reply All needed?
- Names spelled correctly? (Check the client's email signature.)
- Read it **aloud** once — awkward sentences become obvious.


<div class="callout callout-tip">

**Tip:** Indian keyboards and phone typing often add a space before commas and question marks ("Hi , how are you ?"). It's a small thing, but international readers notice it. Do a quick search for " ," and " ?" before sending an important document.

</div>



<div class="callout callout-gujarati">

**ગુજરાતી સમજ:** મોકલતાં પહેલાં ચકાસો: મુખ્ય વાત શરૂઆતમાં છે? વિનંતી ચોક્કસ છે અને તારીખ છે? અલ્પવિરામ (,) અને પ્રશ્નાર્થ ચિહ્ન (?) પહેલાં જગ્યા નથી ને? "pls", "u" જેવા ટૂંકા શબ્દો client ને નથી લખ્યા ને? Attachment ખરેખર જોડ્યું છે? છેલ્લે એક વાર મોટેથી વાંચો.

</div>


## Common Mistakes

| Wrong | Right | Why |
|---|---|---|
| Subject: Hi | Subject: Request: VPN access by Friday | The subject should say topic and action. |
| Respected Sir, (to an international client) | Dear Mr. Shah, / Hi Rakesh, | More modern and widely used. |
| I am writing this mail to inform you that… | Quick update: … / I'm writing to let you know… | Get to the point. |
| PFA. | I've attached the October invoice. | Clearer, and says what is attached. |
| Kindly revert at the earliest. | Could you reply by 3 p.m. today? | A specific deadline gets action. |
| Can we prepone the call? | Can we move the call earlier? | "Prepone" is less clear internationally. |
| Please check the same. | Please check it. | "It" is more natural internationally. |
| The meeting is on 10/11. | The meeting is on Tuesday, 10 November. | 10/11 means October 11 in the US. |
| Hi Priya , can you check ? | Hi Priya, can you check? | No space before punctuation. |
| The API and it's endpoints | The API and its endpoints | "Its" is possessive; "it's" = it is. |
| (Slack) Hi … (waits) | Hi Dev, quick question: … | Put the question in the first message. |
| Team to look into it. | Karan to find the root cause by Wed, 4 Nov. | One owner, one verb, one date. |
| Upload not working. | Upload fails with "Network error" for PDFs over 10 MB. | Specific bug titles save time. |
| URGENT!!! PLS CHECK | Urgent: login fails for all users since 2:10 p.m. Can someone check? | Calm, specific urgency. |
| Let's discuss about it. | Let's discuss it. | "Discuss" takes no "about". |

## Remember This

- **Purpose first.** The first two lines say why you're writing and what you need.
- **Specific asks:** who, what, by when — with a date written in words and a time zone.
- **Short paragraphs, bullets and numbered steps.** One main topic per message.
- **Neutral tone** is the default: "Hi Priya," … "Could you…?" … "Thanks," … "Best regards,".
- **Subject lines** say topic + action: "Request: …", "Action needed: …", "FYI: …".
- **Templates:** request, follow-up, reminder, apology, leave, introduction, escalation, declining, sharing, client update, meeting request, out-of-office.
- **Chat:** greeting + question in one message; use threads; channels for work questions; careful with @channel; set your status.
- **Status updates:** lead with Green/Amber/Red and the key point; be honest early.
- **Meeting summaries:** decisions, action items with owner and date, open questions — within 24 hours.
- **Help requests:** context, goal, what you tried, exact error, specific question; close the loop.
- **Feedback:** specific (SBI), private for criticism, about the work; receive it with thanks.
- **Bug reports:** title, environment, steps, expected vs actual, frequency, impact.
- **Indian English:** fine with Indian colleagues; for international readers, choose the more widely understood option.
- **Check before sending:** punctuation spacing, its/it's, attachments, recipients, read aloud.


<div class="callout callout-remember">

**Remember This:** Good professional writing is not about difficult words. It's about making the reader's job easy: they should know what you want and by when after reading the first two lines.

</div>


## Vocabulary Review

| Word or phrase | Meaning | ગુજરાતી | Example |
|---|---|---|---|
| purpose | the reason you are writing | હેતુ | State your purpose in the first line. |
| BLUF | bottom line up front | મુખ્ય વાત શરૂઆતમાં | Use BLUF in status emails. |
| subject line | the title of an email | email નો વિષય | Write a clear subject line. |
| neutral tone | polite, friendly, not too formal | સંતુલિત, નમ્ર ભાષા | Neutral tone works for most emails. |
| attach / attachment | add a file / the file added | જોડવું / જોડેલી file | I've attached the invoice. |
| follow up | contact again about something | ફરી યાદ અપાવવું | I'll follow up on Friday. |
| reminder | a message to help someone remember | યાદ અપાવતો સંદેશ | A reminder about the code freeze. |
| escalate | raise a problem to a higher level | ઉપરી સુધી મુદ્દો લઈ જવો | I'd like to escalate this delay. |
| decline | say no politely | નમ્રતાથી ના પાડવી | I had to decline the request. |
| out of office | away from work | ઓફિસથી ગેરહાજર | My out-of-office reply is on. |
| thread | a chain of replies to one message | એક સંદેશ પરના જવાબોની સાંકળ | Please reply in the thread. |
| heads-up | an early warning | અગાઉથી જાણ | Just a heads-up: the API will change. |
| status (Green/Amber/Red) | on track / at risk / serious problem | સ્થિતિ (બરાબર / જોખમ / ગંભીર) | The project is Amber this week. |
| action item | a task with an owner and a date | જવાબદારી સાથેનું કાર્ય | Every action item needs an owner. |
| owner | the person responsible | જવાબદાર વ્યક્તિ | Karan is the owner of this task. |
| close the loop | tell people the final outcome | અંતિમ પરિણામ જણાવવું | Close the loop when the bug is fixed. |
| constructive feedback | helpful criticism | સુધારા માટેનું સૂચન | Give constructive feedback privately. |
| steps to reproduce | actions that make a bug appear | ભૂલ ફરી ઉભી કરવાનાં પગલાં | Add clear steps to reproduce. |
| expected vs actual result | what should happen vs what happens | અપેક્ષિત અને વાસ્તવિક પરિણામ | Always write expected and actual results. |
| imperative | an instruction form of a verb | આદેશાર્થ | "Run the tests" is in the imperative. |
| widely understood | clear to most English speakers | વ્યાપક રીતે સમજાય તેવું | Use widely understood alternatives. |
| proofread | check for mistakes before sending | મોકલતાં પહેલાં ભૂલો તપાસવી | Proofread important emails aloud. |

## Revision Schedule

- **Day 1 (the day you finish the chapter):** Re-read the Remember This list. Rewrite one real email you sent this week using the principles in section 23.1. Redo Exercise 23.1.
- **Day 3:** Re-read section 23.4. Choose the three templates you need most and copy them into your notes or email drafts folder. Redo Exercises 23.3 and 23.4 without looking at the answers.
- **Day 7:** Re-read sections 23.5–23.7. For one week, follow the chat rules (no lone "Hi", use threads) and send at least one meeting summary with action items. Redo Exercise 23.6.
- **Day 14:** Re-read sections 23.9–23.11. Write one real bug report using the template, and give one piece of specific positive feedback in writing (SBI). Redo Exercise 23.11.
- **Day 30:** Take the Chapter Test again. Compare an email you wrote on Day 1 with one you write today, using the checklist in section 23.12. Note your two most common remaining mistakes and add them to your personal error log (Chapter 27.1).


<div class="callout callout-tip">

**Tip:** When you finish the lessons, go to [Chapter 23 — Practice and Chapter Test](practice.md).

</div>
