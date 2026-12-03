from ticket_engine.cleaning import(
    decode_html_entities,
    remove_html_tags,
    normalize_text
)

message = """
<p>My <b>PAYMENT</b> failed</p>
<p>Please help &amp; refund</p>
"""

# Step 1: Decode HTML entities.
decoded = decode_html_entities(message)

# Step 2: Remove HTML tags.
without_html = remove_html_tags(decoded)

# Step 3: Normalize whitespace and case.
cleaned = normalize_text(without_html)

print("Original:       ", repr(message))
print("Decoded:        ", repr(decoded))
print("Without HTML:   ", repr(without_html))
print("Final cleaned:  ", repr(cleaned))
