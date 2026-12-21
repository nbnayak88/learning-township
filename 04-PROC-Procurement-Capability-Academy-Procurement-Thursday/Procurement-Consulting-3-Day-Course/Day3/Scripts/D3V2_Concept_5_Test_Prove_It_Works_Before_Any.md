# D3V2: Concept 5: Test: Prove It Works Before Anyone Depends on It
*Duration: 12-15 min · Purpose: Test strategy, end-to-end scripts, SIT, UAT with pilot suppliers and defect triage*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Hope isn't a test strategy.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Test: Prove It Works Before Anyone Depends on It**. Testing runs through Realize and peaks just before Deploy. [show slide: concept map]

**1. What is the concept?**

Testing proves the solution meets the agreed requirements. A test strategy sets the levels: unit tests for each setting, system integration testing across S/4HANA, SAP Ariba and SAP Business Network, user acceptance testing by the client, and regression after fixes. In procurement you also test with pilot suppliers using test accounts on the network. Scripts trace to backlog IDs, and defects go through a daily triage.

**2. Why is it important?**

Untested scenarios become production incidents, and in procurement that means suppliers who don't get orders, invoices that won't match and payments that go out late. User acceptance testing is also the client's sign-off that the system does what they need, which protects you and them.

Here's a pattern you'll meet often. A team tests the straight path from requisition to invoice but forgets change orders and partial deliveries. In week one live, a supplier ships in two parts, invoices once, and the invoice sits in exception. Scripts traced to the backlog would have shown the gap. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Every requirement traced to a passed test

- Defects found and fixed before buyers and suppliers see them

- Client sign-off based on evidence

- A regression pack you reuse after every release

**In your stream and sector.** Procure-to-Pay needs end-to-end tests from requisition to payment, including three-way match and every approval path. Sourcing needs a full event run with test suppliers. Materials and Industrials need tests that start from material requirements planning.

**Your template.** Open the Test Script Pack and Defect Log below. Write one script per scenario with expected results, then log every defect with a severity and an owner.

**Take notes.** Write down one procurement scenario from your stream that you think most teams forget to test. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 6, Deploy and Run: Cutover, Go-Live and Hypercare.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Test Script Pack and Defect Log
**Closing CTA:** Share your notes below; next video.

---
