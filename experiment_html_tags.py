
from ticket_engine.cleaning import remove_html_tags


test_cases = [
    "<p>My payment failed</p>",
    "My <b>payment</b> failed",
    "My payment failed<br>Please help",
    "<div><p>Refund required</p></div>",
    "Order number: <b>#AB-123</b>",
    "No HTML tags in this message",
    "My payment failed<br>Please help",
    "<p>Payment failed</p><p>Refund required</p>",
]

for index, text in enumerate(test_cases, start=1):

    result = remove_html_tags(text)

    print(f"\nTest {index}")
    print("Input: ", repr(text))
    print("Output:", repr(result))
