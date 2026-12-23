# Quick Reference Guide — Doctor / Consultant (ClinicalUser)

**Login Account (Local Training):** `dev.doctor`

## Key Steps
1. **Chapter 1: Clinical Care & Privilege Governance** — Verified Doctors conduct OPD consultations, confirm patient identity, document SOAP notes, record allergies and ADR-022 ICD-10 or SNOMED CT diagnoses, sign e-prescriptions, and request IPD admissions.
2. **Chapter 2: Login & Clinical Worklist** — Sign in, select your Hospital and Working Department, and open Clinical worklist. Notice queue rows show token numbers without exposing patient identity until you open the encounter.
3. **Chapter 3: Identity Confirmation, Charting, Diagnosis & e-Rx** — Open an encounter, check the patient identity confirmation box, review allergies and visit history, record structured diagnoses, write prescriptions, and sign the consultation. Signed records are immutable; corrections use append-only amendments.
4. **Chapter 4: Practical Consultation Workflow** — Walk through selecting a token, reviewing booked appointments, and verifying that unverified clinical accounts can draft but receive 403 on signing.
5. **Chapter 5: Common Clinical Mistakes & Restrictions** — Do not create duplicate encounters for completed visits. Doctors cannot dispense pharmacy stock or self-approve their own IPD admission requests.
6. **Chapter 6: Daily Clinical Routine** — Review your booked appointments, sign all completed encounters before leaving, and sign out cleanly.
7. **Chapter 7: Summary** — You now know how to deliver safe, audited outpatient care in HeapCare.
