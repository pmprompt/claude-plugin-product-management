# User Stories — Synthetic Example

Synthetic example; all names and details are placeholders.

**Input:** PRD says: "Team admins can invite members by email. Invited people get access after accepting. Only admins can invite. Invites expire after 7 days."

## Story 1: Admin sends an email invite
**Story:** As a team admin, I want to invite a member by email so that they can join my workspace.
**Context / evidence:** PRD scope "Team admins can invite members by email"; assumption that any valid email can be invited unless domain restrictions are confirmed.
**Acceptance criteria:**
- [ ] Given I am a team admin, when I enter a valid email and send the invite, then the invite appears as pending with the invitee email and sent date.
- [ ] Given I am not a team admin, when I view the invite action, then it is unavailable and the API rejects invite creation.
- [ ] Given I enter an invalid or empty email, when I submit, then the invite is not created and an error explains why.
**Edge cases:** Duplicate invite — open question; should a resend replace the pending invite?
**Dependencies:** Email delivery service.
**Open questions:** Can admins invite someone outside their domain? Not specified in the PRD.
**Estimate:** [not supplied]

## Story 2: Invitee accepts an invite
**Story:** As an invited person, I want to accept an invite so that I can access the workspace.
**Acceptance criteria:**
- [ ] Given I have a valid pending invite, when I accept it, then I gain the invited workspace role and the invite shows accepted.
- [ ] Given my invite has expired, when I open it, then I see that it expired and cannot gain access.
- [ ] Given I accept an invite already accepted or revoked, when I open the link, then I see an error and no access changes.
**Edge cases:** Invitee already has an account vs needs to create one — open question about sign-up flow.
**Dependencies:** Auth flow; invite expiry job.
**Open questions:** What happens to workspace access if an invite was sent to the wrong email?

## Splitting notes
Split by user journey: admin creates invite, invitee accepts, admin revokes or resends. Revoke/resend are not in the supplied PRD and are out of scope until confirmed.

## Out of scope
Bulk CSV invites, domain auto-join, and invitation analytics were not specified.

## Proposed tracker issues
Create Story 1 and Story 2 after open questions are answered. Not created.
