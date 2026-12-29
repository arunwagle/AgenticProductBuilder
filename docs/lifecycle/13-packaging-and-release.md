# Phase 13 · Packaging, deployment and release

[← Product review](12-product-review.md) · [All 15 phases](README.md) · [Production operations →](14-production-operations.md)

Deliver a reproducible artifact and verify exactly what reached the authorized destination.

## Step 87 · Build installation and bootstrap paths

**Owner** — DevOps Engineer

Create a bootstrap path that checks the operating system, toolchain, available storage and required configuration before making changes. Exercise it on a clean host and repeat it on an initialized one. Explain how an interrupted setup resumes without overwriting existing settings or user data.

**Evidence for review** — Show repeatable setup with prerequisites and safe failure behavior.

## Step 88 · Configure CI and delivery automation

**Owner** — DevOps Engineer

Configure checks for the relevant branch and release events. Give build jobs only the permissions they need and isolate publication credentials from untrusted changes. Verify that a failing check prevents the intended release path and confirm that the recorded CI result belongs to the revision being shipped.

**Evidence for review** — Verify checks, permissions and release conditions on the intended revision.

## Step 89 · Produce versioned packages

**Owner** — DevOps Engineer

Build the artifact from an identified source revision with recorded dependency versions. Inspect the archive for missing runtime files, accidentally included secrets and private fixtures. Record its version, target platform, filename and checksum so a recipient can verify which artifact was tested.

**Evidence for review** — Link artifacts and integrity records to a source revision.

## Step 90 · Verify installation, upgrade and rollback

**Owner** — QA Engineer

Install the actual package in a clean environment, then upgrade a separate installation containing representative data. Exercise a critical journey after both operations. Test rollback or the documented recovery alternative and compare saved data before and after. Identify any format change that prevents a direct downgrade.

**Evidence for review** — Record clean and existing installation results including data preservation.

## Step 91 · Finalize documentation, release notes and authorized publication

**Owner** — Technical Writer

Follow the published quick start using only the distributed files. Write release notes covering user-visible changes, known limitations, upgrade instructions and recovery. Obtain the package review and run the smoke check before authorized publication. Confirm destination, visibility and version afterward. For local delivery, record the artifact path and explicitly state that publication did not occur.

**Evidence for review** — Verify instructions and record delivery destination, version and actual publication status.

[← Product review](12-product-review.md) · [All 15 phases](README.md) · [Production operations →](14-production-operations.md)
