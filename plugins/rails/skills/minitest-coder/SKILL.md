---
name: minitest-coder
description: "Minitest tests for Ruby and Rails."
---

# Minitest Coder

**No Test-Induced Design Damage:** never add production indirection only to make a test easier.

## Coverage Budget

- **Heavy**: model tests for domain invariants and controller/integration tests for full request flows, authorization, formats, and state changes.
- **Focused**: system tests for critical happy paths and cross-browser behavior that lower layers cannot prove.
- **Light**: jobs, mailers, broadcasts, and channels unless they contain real branching or security-sensitive behavior.
- **Avoid**: view tests, trivial delegation tests, and tests that only assert Rails framework behavior.

Do not duplicate the same behavior assertion at every layer. Pick the lowest layer that proves the behavior and add an integration test when wiring or authorization matters.

## Writing Tests

- Use `test "..." do` and `setup`. Use `describe`/`let` only if the Gemfile has `minitest-spec-rails`.
- Start every test file with `require "test_helper"`.
- Mirror the app structure: `app/models/user.rb` -> `test/models/user_test.rb`.
- Do not freeze fixtures: use `assert_includes`/`refute_includes` and `assert_difference`, and check that a record that must be filtered out is absent. Compare the exact collection only when the full set or its order is the contract.

## Mocking and Stubbing

Stub external boundaries such as network calls, time, payment providers, object storage, and randomness. Avoid mocking internal application methods just to prove a private call happened.

A mock of your own adapter proves only what the caller sends to the adapter. Test the adapter against a stubbed HTTP boundary (WebMock or VCR).

Minitest 6 moved `stub` and `Minitest::Mock` into the `minitest-mock` gem: add `gem "minitest-mock"` to the test group and `require "minitest/mock"`.

| Method | Purpose |
|--------|---------|
| `obj.stub :method, value do ... end` | Stub a return value for the length of the block |
| `Minitest::Mock.new` | Verify a call to an external boundary, or a call that is the unit's contract |
