# Session 2 of 10 - Data Basics

Level 1 Pre-Foundation - Terminology - 2 hours - SuccessLabs Academy

**Objective:** Read and describe a simple data model in plain words.

**Outcome:** You can look at any app's data and say what the tables, fields, records and relationships are, and why a spreadsheet stops working at scale.

**Deliverable:** 'Data in words' sheet: three tables for a property business, with fields, types and one relationship each.

**Before you start:** Have your session 1 glossary open. Pick a documentation page that shows sample tables (for example the standard tables in a vendor's data service).

## Activities

| Time | Activity | What you do | Output |
|---|---|---|---|
| 0:00-0:10 | Warm-up | Without notes, run the session 1 rapid review. Fix any miss before moving on. | Session 1 score |
| 0:10-0:25 | Vocabulary sprint | Flash the 11 data terms below. | Terms marked know / shaky |
| 0:25-1:05 | Learn | Read an introduction to a platform's data service and a domain-model basics unit. Capture three reasons a shared spreadsheet fails when many people use it. | Three reasons, each with a property-business example |
| 1:05-1:45 | Explore | Open the documentation for two sample tables. For each, list fields and data types. Then write Property, Unit and Lease in words: fields, types, and how they relate (one property has many units; one unit has many leases over time). | 'Data in words' sheet |
| 1:45-1:55 | Teach-back | Explain a one-to-many relationship in four sentences using a building and its units. | Four-sentence note |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. | Checklist score |

## Key terms

- **Table:** A named collection of similar things, such as Properties or Units.
- **Field (column):** One piece of information kept about every item, such as monthly rent.
- **Record (row):** One item in a table, such as Unit 204.
- **Data type:** The kind of value a field holds: text, number, date, yes/no, or choice.
- **Unique ID:** A value that identifies one record and no other.
- **Relationship:** A link between tables. One property having many units is a one-to-many relationship.
- **Data source:** Where an app's data lives: the platform's own tables, a spreadsheet, or another system.
- **Spreadsheet vs database:** A spreadsheet is flexible and easy for one person. A database enforces structure, links between tables and permissions for many users.
- **Import:** Loading existing data into a table.
- **Choice field:** A field limited to a fixed list of options, such as lease status.
- **Required field:** A field that must be filled in before a record can be saved.

## OmniSpace anchor

Maya Patel (property) and Sofia Tan (digital) both depend on trustworthy property data. The case states that property counts, revenue and headcount are not supplied, so every field and example here is illustrative. Do not invent numbers.

## Resources

- A vendor introduction to its data service (for example Microsoft Dataverse overview) - Search the title; read the overview only.
- Mendix Academy: domain model basics - Search the title; first lesson only.
- Any vendor-neutral 'spreadsheet vs database' explainer - Pick one under 15 minutes.

Links were found during research on 19 December 2026 and not reopened since. Items without a link are search titles; check the current link before you schedule them.

## Five-minute rapid review

- [ ] Table vs record, in one sentence each.
- [ ] Name the data type for rent, move-in date and unit status.
- [ ] Explain what a relationship does, using properties and units.
- [ ] Give two reasons a spreadsheet breaks with many users.
- [ ] Say what makes a field required.

## Boundary

No normalisation theory, no schema design decisions, no performance tuning. Read and describe only.

## Carry forward

Session 3 turns data into what a user actually sees: screens.

---
Fictional case study (OmniSpace Real Estate Ltd.). Examples and amounts are illustrative. Self-assessment only; not a certificate.
