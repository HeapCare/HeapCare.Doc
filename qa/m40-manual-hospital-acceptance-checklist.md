# M40 Manual Hospital Usability & Accessibility Acceptance Checklist

> **Governance note:** Automated contrast, Playwright accessibility, and keyboard-navigation checks pass in CI, **but do not substitute for a real moderated hospital usability and WCAG 2.2 AA manual evaluation**. Do not mark M40 complete until an authorized clinical/UX reviewer signs off on all items below using synthetic test data only.

## 1. Multilingual & Localization (`en-IN`, `hi-IN`, `mr-IN`)
- [ ] Switch shell language between English (`en-IN`), Hindi (`hi-IN`), and Marathi (`mr-IN`); verify `document.documentElement.lang` updates and navigation/actions remain legible without truncation.
- [ ] Verify hospital-timezone date/time formatting adapts to the selected locale on queue, appointment, billing ledger, and Patient Chart screens.
- [ ] Confirm clinical terminology and statutory invoice labels are reviewed by hospital clinical and finance owners.

## 2. Keyboard Navigation & Focus Management
- [ ] Navigate the entire shell (`Overview`, `Patient desk`, `Appointments`, `Arrival queue`, `Clinical worklist`, `Billing and payments`, `Facility and beds`, `Admission decisions`) using `Tab` / `Shift+Tab` / `Enter` / `Space` only.
- [ ] Verify visible focus rings (`>= 2px`) on all interactive controls, including mobile drawer navigation and modal dialogs.
- [ ] Verify receipt printing, role assignment creation/revocation, and Patient Chart section switching work via keyboard without focus traps.

## 3. Screen-Reader & Accessible Status Announcements
- [ ] Verify `aria-busy`, `role="status"`, and `role="alert"` announcements for department worklist loading, historical encounter note loading, pagination progress, and inline validation errors.
- [ ] Verify all form inputs have programmatic `<label>` or `aria-label` associations and descriptive error messages.

## 4. Responsive Layout & Multi-Tab Patient Safety
- [ ] Verify tablet (`1024px`) and mobile (`390px`) layouts have no horizontal overflow and meet minimum `44x44px` / `24x24px` target-size expectations.
- [ ] Verify Patient Identity Banner (`Name`, `DOB` / `MRN`) remains unambiguous across multi-tab patient workspace switches and clears stale drafts on patient/hospital/department change.

## 5. Sign-Off Record
| Reviewer Role | Name | Date | Outcome | Notes |
|---|---|---|---|---|
| Clinical Lead | _Pending_ | | | |
| Hospital Operations | _Pending_ | | | |
| Accessibility Reviewer | _Pending_ | | | |
