# F31 — Replace the home page QR code with a Join card
**Priority**: Medium
**Date Created:** 2026-12-17
**Done:** yes
**Tasks File Created:** yes
**Tests Written:** yes
**Test Passing:** yes

**Description**:

* The home page asks people to join with a QR code, which is little use to someone already on the site, and a link at the end of the mission text.
* **A Join card beside the intro replaces both.** The user chose it on 2026-12-17 from three mockups: in the intro, card beside it, or menu bar.

**The card**:

* It has the heading "Join a group that meets in person", an email box with a Join button, and the note "Next: a few quick questions."
* On a desktop the intro moves left and the card sits to its right. On a phone the card goes below the intro.
* It works in light and dark mode.

**What Join does**:

* It opens the existing Google signup form in a new tab, with the email already filled in. The visitor answers the rest and submits it there.
* It's a plain HTML form, with no JavaScript.
* **The site doesn't store the email.** It goes straight to Google, so the spec's "no in-site data collection" still holds. If the visitor doesn't finish the form, the email is never recorded.

**Settings**:

* `config/site.json` gets the form's full address and the ID of its email question, in place of `signup_url`. The short `forms.gle` link is replaced because the card needs the full address.
* If the email question is ever deleted and recreated in Google Forms, its ID changes and must be updated here. Editing its wording is fine.

**What goes away**:

* The QR image, the code that generates it, its styles and tests, and the `segno` and `zxing-cpp` packages.
* The "→→JOIN BOSTON ROBOT HACKERS" link in `content/home.md`.
* Printed QR codes aren't affected, since they don't use the site's image.

**For the user to do in Google Forms** (not needed for this to work):

* Done 2026-12-17: remove the first section break, so people don't land on a welcome page with no sign of their email.
* Consider making everything optional except name, email and the mailing list choice.

**Non-goals**:

* A Join button in the menu bar or on other pages.
* Saving the email as soon as someone clicks Join, which would need a mailing list service.
* Removing the "Home | Community" line, which is still undecided.

## How to Demo
**Setup**: `make try`.

**Steps**:

1. Open Home at desktop and phone widths, in light and dark mode.
2. Click Join with the box empty, then with something that isn't an email.
3. Enter an email and click Join.
4. In the Google Form, go to the email question. Don't submit.
5. Click the signup link on the About page.

**Expected output**:

* The card matches mockup B, and there's no QR code or join link in the mission text.
* The browser refuses an empty or invalid email.
* The form opens in a new tab with the email filled in.
* The About page link opens the same form.

## Process Gate
After creating this feature file and the corresponding task file, **stop and present the plan to the user**. Do not write any code or content until the user gives explicit approval to proceed.
