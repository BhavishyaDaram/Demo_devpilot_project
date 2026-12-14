# The GitHub issue to create (it will be issue #1)

Title:
validate_email accepts an address with nothing before the @

Body:
`validate_email('@example.com')` returns True but should return False.
An address needs exactly one `@`, text before it, and a domain after it
that contains a dot. Please fix it and add a unit test.
