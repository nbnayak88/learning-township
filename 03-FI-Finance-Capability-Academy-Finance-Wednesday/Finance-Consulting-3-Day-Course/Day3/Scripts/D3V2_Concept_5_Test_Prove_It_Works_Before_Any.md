# D3V2: Concept 5: Test: Prove It Works Before Anyone Depends on It
*Duration: 12-15 min · Purpose: Test strategy, scripts, SIT, UAT, close test and defect triage*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Hope isn't a test strategy, and it definitely isn't a close strategy.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Test: Prove It Works Before Anyone Depends on It**. Testing runs through Realize and peaks just before Deploy. [show slide: concept map]

**1. What is the concept?**

Testing proves the solution meets the agreed requirements. A test strategy sets the levels: unit tests for each setting, system integration testing across interfaces, user acceptance testing by the finance team, a full period-end close test, and regression after fixes. Test scripts trace back to backlog IDs, and defects are logged, prioritised and fixed in a daily triage.

**2. Why is it important?**

Untested scenarios become production incidents, and in finance that means wrong payments, misstated balances or a close that slips. User acceptance testing is also finance's evidence-based sign-off.

Here's a pattern you'll meet often. A team tests postings thoroughly but never runs a full month-end close in the test system. The first real close finds that foreign currency revaluation posts to the wrong accounts and the accruals don't reverse. A close test traced to the backlog would have shown that those requirements had no test. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Every requirement traced to a passed test

- Defects found and fixed before finance users see them

- Sign-off based on evidence, which auditors respect

- A regression pack you reuse after every release

**In your stream and sector.** Treasury needs payment and statement files tested with each bank. Tax needs e-invoices and statutory reports tested per country. Asset Accounting needs a depreciation run tested. Financial Services needs test evidence auditors accept.

**Your template.** Open the Test Script Pack and Defect Log below. Write one script per scenario with the expected posting, then log every defect with a severity and an owner.

**Take notes.** Write down one period-end step from your stream that you think most teams forget to test. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 6, Deploy and Run: Period-End Cutover, Go-Live and Hypercare.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Test Script Pack and Defect Log
**Closing CTA:** Share your notes below; next video.

---
