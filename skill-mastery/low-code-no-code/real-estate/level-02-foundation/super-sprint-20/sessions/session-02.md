# Foundation Session 2 of 10 - Building the Data Foundation

Standard configuration - 2 hours - SuccessLabs Academy

**Objective:** Create tables, fields, choices and relationships the standard way, and load starter data.

**Outcome:** You can set up three related tables, choose sensible field types, add a lookup and import a small sample, and say why each choice was made.

**Deliverable:** Data sheet: three tables, fields, types, relationships, plus a screenshot or written click-path.

## Key concepts

- **Standard table vs custom table:** Standard tables ship with the platform (contacts, accounts). Custom tables are ones you add.
- **Lookup (relationship field):** A field that points to a record in another table, such as a lease pointing to a unit.
- **Choice (option set):** A field limited to a fixed list, such as lease status.
- **Calculated field:** A field whose value is worked out from others, such as days to lease end.
- **Primary name / key:** The field that identifies a record to people and to the system.
- **Import mapping:** Matching spreadsheet columns to table fields when loading data.

## Activities

| Time | Activity | What you do |
|---|---|---|
| 0:00-0:10 | Warm-up | Run the previous rapid review with no notes. |
| 0:10-0:50 | Learn | Official data-service tutorial: create a table, add columns, relate two tables, import a file. |
| 0:50-1:35 | Guided practice | Build Property, Unit and Lease tables. Add Lease Status as a choice, Lease End as a date, and Days To End as a calculated field. Import ten fictional leases. |
| 1:35-1:55 | Teach-back | Explain why Lease Status is a choice field and not free text, in four sentences. |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. |

## OmniSpace anchor

Maya Patel (property) and Sofia Tan (digital) both depend on trustworthy property data. Note which table each would trust most. The case gives no property counts, so all rows are fictional.

## Resources

- Official data-service introduction for one platform - Search 'data service introduction tables columns'.
- Mendix Academy: domain model - Search the title; first lesson.
- Any 'import CSV into table' tutorial for your platform - Pick one under 15 minutes.

## Five-minute rapid review

- [ ] Standard vs custom table, one example each.
- [ ] What does a lookup do?
- [ ] Why choice over free text?
- [ ] What is a calculated field?
- [ ] What goes wrong if import columns are mapped incorrectly?

---
Fictional case study. The Lease Renewal Tracker is a classroom scenario, not OmniSpace design. Self-assessment only.
