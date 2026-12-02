# Interface copy

The craft rules for any string on a Thoven screen or in a Thoven email: labels, buttons, errors, empty states, confirmations, status lines. `BRANDING.md` sets the voice and the words; these rules make each string tell people what to do next.
How copy renders (`text-transform`, truncation, smart punctuation) belongs to better-typography. Error markup, announcements and accessible-name attributes belong to better-accessibility. Room for longer strings belongs to better-layout. The destructive button's colour belongs to better-colors.

## Inventory first

Before you write or review, read the copy around the change: the component, its siblings in the same flow and the matching rows of `BRANDING.md` section 2 and `design/lexicon/LEXICON.md`. List the noun for each object and the verb for each action as they already appear. New copy uses those terms; a synonym is a finding only where one thing is named two ways.

## One voice, one vocabulary

A local edit keeps the voice the flow already has. If it is "Archive" in the menu, it is "Archive" in the toast. A multi-step flow uses one vocabulary: one word to enter, one to advance ("Continue" or "Next", never both), "Done" to finish. Tone follows the stakes:

| Context | Tone |
| --- | --- |
| Success, onboarding, empty states | Warm, can be light |
| Routine actions, settings | Neutral, minimal |
| Errors, destructive confirmations | Calm, plain, no playfulness |
| Data loss, security, payment | Serious, explicit |

Address the reader as "you". In an error, "we" reads as deflection: "Unable to load lessons. Check your connection and try again." Use possessives sparingly ("Favorites" over "Your favorites") and never mix "My account" with "Your settings" in one flow. Match the device: "tap" on touch, "click" with a pointer, "select" for both.

## Strings

- **Buttons** start with a verb naming the action: "Send", "Save draft", "Cancel lesson". An icon-only button's accessible name names the action ("Delete file"), never the glyph.
- **Links** name their destination: "Read the billing help", never "Click here". Two "Learn more" links on one page each get a suffix: "Learn more about packages".
- **Capitalization**: one case per element type, sentence case by default. "Save Changes" beside "Discard changes" reads as sloppy.
- **Toggles** describe the ON state: "Send lesson reminders", never "Don't send lesson reminders". Link straight to a setting rather than describing the path to it.
- **Placeholders** show a realistic example in the accepted format (`name@example.com`), never an instruction.
- **Whole sentences**: a count sits inside one string with its plural handled (`{count, plural, one {# lesson} other {# lessons}}` or a helper), never `"You have " + n + " lessons"`. Dates, money and lists go through `Intl` with the user's locale, never `toLocaleDateString()` with no locale or a date built from `getMonth()`.

## Errors say how to fix, beside the field

| Bad | Good |
| --- | --- |
| That password is too short | Choose a password with at least 8 characters |
| Invalid date | Enter a date as MM/DD/YYYY |
| Oops! Something went wrong. | Unable to save. Check your connection and try again. |

No blame, no "oops", no exclamation marks. Phrase hints positively ("Use at least 8 characters"). Show a known requirement as helper text before input. When the same error keeps firing, redesign the interaction so it cannot happen.

## Undo or confirm

Prefer undo when the action is reversible and frequent: act at once, then "Lesson archived. Undo". Confirm first when it cannot be reversed, affects other people, or destroys many items:

| Situation | Copy |
| --- | --- |
| Reversible, frequent | Toast "File archived" with an `Undo` action |
| Irreversible, one item | Title "Delete 'Scales week 3'?" Body "This permanently deletes the file and its 2 comments." Buttons `Delete file`, `Cancel` |
| Irreversible, many items | Title "Delete 12 files?" Body "You can't undo this." Buttons `Delete 12 files`, `Cancel` |
| Affects other people | The body names who: "Emma's parents lose access to this folder." |
| Account-level | Field "Type 'DELETE' to confirm"; the button stays disabled until it matches |

The title names the action and the object, never "Are you sure?". Buttons are verb plus object, never `Yes` and `No`.

## Empty states and status lines

An empty state says what this place is and offers one next action: "No files yet. Files you share with a student show up here." plus `Upload a file`. A filtered empty state names the query and offers an exit: "No teachers match 'cello'. Clear filters". Never park lasting information in an empty state; it vanishes when content arrives.

| State | Pattern | Example |
| --- | --- | --- |
| In progress | -ing verb plus object | "Saving changes…" |
| Done | Object plus past tense, no "successfully" | "Changes saved" |
| Failed | What did not happen, then the next step | "Changes not saved. Check your connection and try again." |
| Unavailable | Why, and what unlocks it, beside the control | "Add a payment method to book" |
| Partial | Counts for both outcomes | "9 of 12 files uploaded. Retry 3 failed files" |

Keep the in-progress and done strings parallel: "Saving changes…" resolves to "Changes saved".

## Detection patterns

| Pattern | Fix |
| --- | --- |
| `Click here`, a link reading `here`, two identical `Learn more` | Name the destination |
| `Oops`, `Something went wrong`, `!` in an error | Say what failed and the next step |
| `" + n + "` or `=== 1 ? "" : "s"` around a sentence | One string with a plural |
| `OK`, `Yes`, `No` on a dialog button | Verb plus object |
| `Are you sure` | Name the action and the object |
| `successfully`, `Please` in a routine instruction | Cut it |
| A toggle label starting `Don't`, `Disable`, `Hide` | Describe the ON state |
| `aria-label="Trash"`, `"Close icon"`, `"X"` | Name the action |
| `Save Changes` beside `Discard changes` | One case per element type |

## Review findings

Severity: **HIGH** misleads the reader or hides how to recover; an error with no way to recover, and a destructive action with neither confirmation nor undo, are always HIGH. **MEDIUM** makes copy harder to act on, or breaks voice, terms or capitalization. **LOW** is isolated polish.

Group findings by the rule broken, highest severity first, one row per root cause listing every location:

| Severity | Location | Before | After | Why |
| --- | --- | --- | --- | --- |

`Location` is `path/to/file:line`. Check every label against the action it invokes, every error for a stated fix and every term against the inventory. A string from the server you could not see is `Not verified`. End with `Block` while any HIGH remains, `Approve` otherwise; never approve what you did not inspect. With nothing to report, say "No interface-copy findings" and what you checked.
