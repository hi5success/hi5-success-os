# Hi5 Success OS: Recap

A one-page overview of what the plugin suite is, what's in it, and where it stands. Last updated 2026-12-07. Update this file whenever something is released.

## What it is
Hi5 Success OS is a set of Claude plugins for Hi5 Success members (real estate agents first, then any business). Each member's Notion workspace is their "brain". The workspace page whose first line is `hi5-os-root: v1` holds the Master Profile, which every skill reads first. Skills scan the profile, the CRM and saved pages before asking anything, and then ask only about what's missing. They draft. They never send, publish, spend money or change a record without the member's OK.

Repo: github.com/hi5success/hi5-success-os. Members install by adding the Hi5 marketplace once and turning on the plugins.

## The plugins (versions as of this recap)

| Plugin | Version | Skills |
|---|---|---|
| Business OS | 1.16.0 | hi5-setup (run first), hi5-next (best next step), hi5-self, hi5-voice-creator, hi5-goals, hi5-bizplan, hi5-bizreview, hi5-bottleneck, hi5-ai-employee, hi5-org-chart, hi5-dashboard, hi5-advisor, hi5-board, hi5-library |
| Content OS | 2.3.0 | hi5-content-plan, hi5-social, hi5-blog, hi5-youtube, hi5-video-edit |
| Marketing OS | 1.9.2 | hi5-email, hi5-newsletter, hi5-linkedin, hi5-landing, hi5-website, hi5-funnel, hi5-seo, hi5-site-audit, hi5-casestudy |
| Real Estate OS | 1.9.4 | hi5-re-daily, hi5-re-crm, hi5-re-prospect, hi5-re-sphere, hi5-re-buyer, hi5-re-listing-appt, hi5-re-listing-launch, hi5-re-seller-updates, hi5-re-transaction, hi5-re-neighborhood, hi5-re-ads, hi5-re-rental, hi5-re-investor, hi5-re-commercial, hi5-re-land-newbuild, hi5-re-roleplay |
| Connectors OS | 1.3.0 | hi5-connector (installs local connectors) |

The member path (what to run, in order) lives in `plugins/business-os/skills/hi5-next/references/path.md`. That file is the single source for it.

## Connectors OS (local connectors on the member's computer)
- **CapCut bridge** (connector 1.2.0): Claude builds CapCut projects and makes transcripts on the computer. Works on **Windows**. **Mac is in testing**: proven on a real M5 Mac (macOS 26.5, CapCut 9.7.1) with the test kit, and the full Mac installer was released 2026-12-07 and still needs its install test (`plugins/connectors-os/mac-test/INSTALL-TEST.md`). The bridge never replaces a project it didn't make.
- **GHL social posting**: schedules posts with media from the computer. The token is typed into a Windows box and saved encrypted. Windows only for now.
- **YouTube uploader**: uploads, schedules and edits videos on the member's own Google project. Private, unlisted or scheduled by default. Windows only for now.
- **Mac for GHL social and YouTube** is next after CapCut. It needs Keychain storage in place of Windows encryption.

## Key decisions
- AI employees: one SOP per AI employee, and the instructions point to the SOP's link instead of copying it. Claude Code folders are the recommended home. `/hi5-bottleneck` offers to build the employee in the same chat.
- The CRM is GoHighLevel first, connected through the HighLevel MCP connector. The GHL private token belongs only to the GHL social connector.
- Video editing is CapCut only (Descript removed; Remotion tabled 2026-11-10).
- No dates on the Vault Homework page. Weeks unlock with a `released` flag.

## Release rules
- The version must match in each `plugin.json` and both marketplace files. Every release gets a changelog entry.
- CI: `bash .github/scripts/validate.sh` must pass before any push.
- Skill descriptions: no ": ", no em dashes, under 900 characters, at least 5 quoted trigger phrases.
- No em dashes anywhere. Profile fields are append only.
- Members get updates by refreshing the marketplace and fully quitting and reopening Claude.

## Related
- Hi5 Vault (vault.hi5success.com), a separate repo: member logins, the Setup and Connectors pages, and the Homework journey (Real Estate, week by week).
- Backlog: `docs/PLUGIN-BACKLOG.md`. Session handoff notes: `HANDOFF.md`.

## Open items
- Mac CapCut install test (needs the Mac tester).
- Mac support for GHL social and YouTube.
- Moving files into a Google Drive G: folder on Windows after the 1.2.0 link fix is untested.
- Vault Homework steps 18 to 20 still show "available soon". Flip them once `/hi5-ai-employee` shows up for members.
- Week 2 and 3 Homework content.
- Notion Dev Log entries for the recent decisions.
