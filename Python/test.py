Python Datatypes Challenges — Beginner → Intermediate → Advanced
Each entry: filename, problem, example(s), hint, complete Python solution (runnable).
Save each block to the named file or copy/paste into a single script and run.

--- BEGINNER ---

1) 1-string-concat.py
Problem:
  Given a list of words, concat them with a single space, trimming extra whitespace from each word.
Example:
  input: ["  hello", "world  ", "  from ", "Py"]
  output: "hello world from Py"
Hint: use strip(), join()

Solution:
#!/usr/bin/env python3

def concat_words(words):
    return " ".join(w.strip() for w in words if w is not None and w.strip() != "")

if __name__ == "__main__":
    words = ["  hello", "world  ", "  from ", "Py"]
    print(concat_words(words))  # hello world from Py

2) 01-string-len.py
Problem:
  Return the length of a string, but count visible characters only (exclude leading/trailing whitespace).
Example:
  "  abc  " -> 3
Hint: strip() then len()
Solution:
#!/usr/bin/env python3
def visible_len(s):
    return len(s.strip())

if __name__ == "__main__":
    print(visible_len("  abc  "))  # 3

3) 01-string-lowercase.py
Problem:
  Convert a string to lowercase preserving non-letter characters.
Example:
  "Hello_123" -> "hello_123"
Hint: lower()
Solution:
#!/usr/bin/env python3
def to_lower(s):
    return s.lower()

if __name__ == "__main__":
    print(to_lower("Hello_123"))  # hello_123

4) 01-string-replace.py
Problem:
  Replace all occurrences of one substring with another, case-sensitive.
Example:
  "foo bar foo", replace "foo" with "baz" -> "baz bar baz"
Hint: str.replace()
Solution:
#!/usr/bin/env python3
def replace_sub(s, old, new):
    return s.replace(old, new)

if __name__ == "__main__":
    print(replace_sub("foo bar foo", "foo", "baz"))  # baz bar baz

5) 01-string-split.py
Problem:
  Split a comma-separated list into trimmed items, ignoring empty items.
Example:
  " a, b,,c " -> ["a","b","c"]
Hint: split(), strip(), filter out empty
Solution:
#!/usr/bin/env python3
def split_csv(s):
    return [item.strip() for item in s.split(",") if item.strip()]

if __name__ == "__main__":
    print(split_csv(" a, b,,c "))  # ['a','b','c']

6) 01-string-strip.py
Problem:
  Remove all leading and trailing whitespace and select characters (like "-*") from both ends.
Example:
  "--hello--" strip "-" -> "hello"
Hint: strip(chars)
Solution:
#!/usr/bin/env python3
def custom_strip(s, chars=None):
    return s.strip(chars) if chars else s.strip()

if __name__ == "__main__":
    print(custom_strip("--hello--", "-"))  # hello

7) 01-string-substring.py
Problem:
  Extract substring between two indices safely (handle negative/too large indices).
Example:
  ("hello", 1, 3) -> "el"; ("hi", 0, 10) -> "hi"
Hint: slicing; clamp indices
Solution:
#!/usr/bin/env python3
def safe_substring(s, start, end):
    n = len(s)
    start = max(0, min(n, start))
    end = max(0, min(n, end))
    return s[start:end]

if __name__ == "__main__":
    print(safe_substring("hello", 1, 3))  # el
    print(safe_substring("hi", 0, 10))    # hi

8) 02-int.py
Problem:
  Parse list of strings into ints, ignoring invalid numbers, return sum.
Example:
  ["1","2","x","3"] -> 6
Hint: int(), try/except
Solution:
#!/usr/bin/env python3
def sum_int_strings(items):
    total = 0
    for item in items:
        try:
            total += int(item)
        except (ValueError, TypeError):
            continue
    return total

if __name__ == "__main__":
    print(sum_int_strings(["1","2","x","3"]))  # 6

9) 02-float.py
Problem:
  Given a list of float strings, compute average with 2 decimal places. Skip invalid inputs.
Example:
  ["1.5", "2", "bad"] -> 1.75
Hint: float(), rounding, Decimal for precise rounding if required
Solution:
#!/usr/bin/env python3
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

def average_floats(items):
    nums = []
    for it in items:
        try:
            nums.append(Decimal(str(it)))
        except (InvalidOperation, ValueError, TypeError):
            continue
    if not nums:
        return None
    avg = sum(nums) / len(nums)
    return avg.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

if __name__ == "__main__":
    print(average_floats(["1.5", "2", "bad"]))  # 1.75

10) 03-regex-findall.py
Problem:
  Extract all email addresses from a string.
Example:
  "contact: a@x.com, b@y.co" -> ["a@x.com", "b@y.co"]
Hint: use re.findall with a reasonable email pattern
Solution:
#!/usr/bin/env python3
import re

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")

def find_emails(text):
    return EMAIL_RE.findall(text)

if __name__ == "__main__":
    print(find_emails("contact: a@x.com, b@y.co"))  # ['a@x.com','b@y.co']

11) 03-regex-match.py
Problem:
  Check if a string is exactly a 4-digit PIN (start-to-end).
Example:
  "1234" -> True, "0123" -> True, "12345" -> False
Hint: use re.fullmatch or ^...$
Solution:
#!/usr/bin/env python3
import re

PIN_RE = re.compile(r"\d{4}$")

def is_pin(s):
    return bool(PIN_RE.fullmatch(s))

if __name__ == "__main__":
    print(is_pin("1234"))   # True
    print(is_pin("12345"))  # False

12) 03-regex-search.py
Problem:
  Search for first URL in text beginning with http or https.
Example:
  "see https://x.com and http://y.com" -> "https://x.com"
Hint: re.search
Solution:
#!/usr/bin/env python3
import re

URL_RE = re.compile(r"https?://[^\s,;]+")

def first_url(text):
    m = URL_RE.search(text)
    return m.group(0) if m else None

if __name__ == "__main__":
    print(first_url("see https://x.com and http://y.com"))

13) 03-regex-replace.py
Problem:
  Mask all digits in a string with 'X' (use regex).
Example:
  "pass 1234" -> "pass XXXX"
Hint: re.sub with \d
Solution:
#!/usr/bin/env python3
import re

def mask_digits(s):
    return re.sub(r"\d", "X", s)

if __name__ == "__main__":
    print(mask_digits("pass 1234"))  # pass XXXX

14) 03-regex-split.py
Problem:
  Split sentence on any punctuation (. , ; :) while keeping words trimmed.
Example:
  "one, two;three.four" -> ["one","two","three","four"]
Hint: re.split with a character class
Solution:
#!/usr/bin/env python3
import re

def split_on_punct(s):
    parts = re.split(r"[.,;:]+", s)
    return [p.strip() for p in parts if p.strip()]

if __name__ == "__main__":
    print(split_on_punct("one, two;three.four"))  # ['one','two','three','four']

--- INTERMEDIATE ---

15) parse-kv-log.py
Problem:
  Given a log line with key=value pairs (values may be quoted), parse into dict.
Example:
  'time=123 user="alice" action=login' -> {'time':'123','user':'alice','action':'login'}
Hint: regex for key=(?:"value"|\S+)
Solution:
#!/usr/bin/env python3
import re

KV_RE = re.compile(r'(\w+)=("([^"\\]*(?:\\.[^"\\]*)*)"|[^"\s]+)')

def parse_kv(line):
    result = {}
    for key, full, quoted in KV_RE.findall(line):
        if full.startswith('"') and full.endswith('"'):
            # unescape simple escapes
            val = quoted.replace('\\"', '"').replace('\\\\', '\\')
        else:
            val = full
        result[key] = val
    return result

if __name__ == "__main__":
    s = 'time=123 user="alice" action=login'
    print(parse_kv(s))  # {'time':'123','user':'alice','action':'login'}

16) sum-mixed-numbers.py
Problem:
  From a text extract integers and floats and return their sum. Accept formats like -3, 4.2, .5
Example:
  "a -1 b 2.5 c .5" -> 2.0
Hint: regex with optional sign and decimals
Solution:
#!/usr/bin/env python3
import re

NUM_RE = re.compile(r"[+-]?(?:\d+\.\d+|\d+\.?|\.\d+)")

def sum_numbers(text):
    nums = [float(m.group(0)) for m in NUM_RE.finditer(text)]
    return sum(nums)

if __name__ == "__main__":
    print(sum_numbers("a -1 b 2.5 c .5"))  # 2.0

17) validate-ipv4.py
Problem:
  Validate IPv4 dotted decimal addresses (0-255 per octet).
Example:
  "192.168.0.1" -> True, "256.0.0.1" -> False
Hint: split and numeric checks OR regex with range checks; prefer numeric checks for clarity
Solution:
#!/usr/bin/env python3
def validate_ipv4(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not p.isdigit():
            return False
        n = int(p)
        if n < 0 or n > 255:
            return False
        # disallow leading zeros like "01" (optional; remove check if allowed)
        if p != "0" and p.startswith("0"):
            return False
    return True

if __name__ == "__main__":
    print(validate_ipv4("192.168.0.1"))  # True
    print(validate_ipv4("256.0.0.1"))    # False
    print(validate_ipv4("01.2.3.4"))     # False (leading zero)

18) currency-format.py
Problem:
  Format a numeric value as currency with thousands separator and two decimals. Input may be str or number.
Example:
  12345.6 -> "12,345.60"
Hint: use Decimal for precision and format specifiers
Solution:
#!/usr/bin/env python3
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

def format_currency(value):
    try:
        d = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    quant = d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    # format with thousands separator
    return f"{quant:,.2f}"

if __name__ == "__main__":
    print(format_currency(12345.6))  # 12,345.60

--- ADVANCED ---

19) unicode-normalize.py
Problem:
  Normalize unicode strings to NFC or NFD and compare visually identical strings.
Example:
  'e\u0301' (e + combining acute) vs 'é' should be equal after normalization.
Hint: unicodedata.normalize
Solution:
#!/usr/bin/env python3
import unicodedata

def equal_visual(a, b, form="NFC"):
    return unicodedata.normalize(form, a) == unicodedata.normalize(form, b)

if __name__ == "__main__":
    a = "e\u0301"
    b = "é"
    print(equal_visual(a, b))  # True

20) overlapping-regex-matches.py
Problem:
  Find overlapping occurrences of "aba" in "ababa" (should find at positions 0 and 2).
Hint: use lookahead: (?=(aba))
Solution:
#!/usr/bin/env python3
import re

def overlapping_findall(pattern, text):
    # pattern should be a plain pattern without lookahead; we'll wrap it
    wrapped = re.compile(r"(?=(" + pattern + r"))")
    return [m.start(1) for m in wrapped.finditer(text)]

if __name__ == "__main__":
    print(overlapping_findall("aba", "ababa"))  # [0,2]

21) big-int-and-performance.py
Problem:
  Compute factorial of n with big integers and measure time for n up to e.g. 10000 (avoid printing huge output).
Hint: use math.prod or iterative multiplication; be careful with memory when printing
Solution:
#!/usr/bin/env python3
import math, time

def factorial(n):
    # math.prod(range(1,n+1)) is available from Python 3.8+, but math.factorial is fastest
    return math.factorial(n)

if __name__ == "__main__":
    n = 1000
    t0 = time.time()
    f = factorial(n)
    t1 = time.time()
    print(f"len(factorial({n})) digits = {len(str(f))}")
    print("time:", t1 - t0)

22) parse-csv-quick.py
Problem:
  Split a CSV-like string where fields may be quoted and contain commas.
Example:
  'a,"b,bb",c' -> ['a','b,bb','c']
Hint: use csv module instead of brittle regex
Solution:
#!/usr/bin/env python3
import csv
from io import StringIO

def parse_csv_line(line):
    f = StringIO(line)
    reader = csv.reader(f)
    return next(reader)

if __name__ == "__main__":
    print(parse_csv_line('a,"b,bb",c'))  # ['a','b,bb','c']

23) custom-titlecase-preserve-acronyms.py
Problem:
  Title-case a phrase but preserve all-uppercase acronyms (e.g., "api for HTTP and oauth" -> "Api For HTTP And Oauth" or preserve known acronyms list)
Hint: split and check word.upper()
Solution:
#!/usr/bin/env python3
KNOWN_ACRONYMS = {"HTTP", "API", "ID", "SQL"}

def smart_title(s):
    parts = s.split()
    out = []
    for p in parts:
        if p.upper() in KNOWN_ACRONYMS:
            out.append(p.upper())
        else:
            out.append(p.capitalize())
    return " ".join(out)

if __name__ == "__main__":
    print(smart_title("api for HTTP and oauth"))  # API For HTTP And Oauth

24) bytes-and-encoding.py
Problem:
  Convert a bytes object containing UTF-8 text to a string, gracefully handling invalid sequences by replacement.
Example:
  b'caf\xc3\xa9' -> 'café'; invalid -> '�' replacement
Hint: bytes.decode('utf-8', errors='replace')
Solution:
#!/usr/bin/env python3
def decode_utf8(b):
    return b.decode("utf-8", errors="replace")

if __name__ == "__main__":
    print(decode_utf8(b'caf\xc3\xa9'))           # café
    print(decode_utf8(b'bad\xffsequence'))       # bad�sequence

--- PRACTICE WORKFLOW & TIPS ---

- Save each challenge into its named file and run it: python3 1-string-concat.py
- Add unit tests using pytest for each function to practice test-driven development.
- For regex tasks, build the pattern in small steps and test with different edge-cases.
- Use the csv module and decimal for real-world robustness (not ad-hoc splitting or float).
- Remember immutability: strings are immutable — many methods return new strings.
- When parsing user input, always include error handling and clear behavior for invalid input.

If you'd like, I can:
- generate these as downloadable files in a ZIP
- produce a single test harness (pytest) that runs all tasks and verifies expected outputs
- add more challenges focused on bytes, memory usage, or OS interaction for DevOps use cases
================
AWS Datatypes Challenges (Beginner → Intermediate → Advanced)
Each challenge: filename, problem description, example(s), hint, complete runnable Python solution.
Focus: parsing/manipulating strings, regex, numbers, datetimes, JSON, and common AWS formats (ARNs, S3 URIs, tags, IAM, etc.)
Save each block to the named file or copy/paste into a single script and run sections individually.

--- BEGINNER ---

1) aws-01-parse-arn.py
Problem:
  Parse an AWS ARN string and return a dict with keys: arn, partition, service, region, account_id, resource.
Example:
  "arn:aws:s3:::my_bucket" -> {'partition':'aws','service':'s3','region':'','account_id':'','resource':'my_bucket'}
Hint: split on ":" with max splits and handle resource which may contain ":" or "/"
Solution:
#!/usr/bin/env python3
def parse_arn(arn):
    # arn:partition:service:region:account-id:resource
    parts = arn.split(":", 5)
    if len(parts) < 6 or parts[0] != "arn":
        raise ValueError("Invalid ARN")
    _, partition, service, region, account_id, resource = parts
    # For s3, resource may begin with '' for bucket with triple colon; normalize
    if resource.startswith("/") and service == "s3":
        resource = resource.lstrip("/")
    return {
        "arn": arn,
        "partition": partition,
        "service": service,
        "region": region,
        "account_id": account_id,
        "resource": resource,
    }

if __name__ == "__main__":
    a = "arn:aws:s3:::my_bucket"
    print(parse_arn(a))

2) aws-02-s3-uri-to-bucket-key.py
Problem:
  Convert s3 URI (s3://bucket/path/to/object) to (bucket, key). Handle leading/trailing slashes.
Example:
  "s3://my-bucket/foo/bar.txt" -> ("my-bucket", "foo/bar.txt")
Hint: remove "s3://" prefix and split once
Solution:
#!/usr/bin/env python3
def parse_s3_uri(uri):
    prefix = "s3://"
    if not uri.startswith(prefix):
        raise ValueError("Not an S3 URI")
    rest = uri[len(prefix):]
    if "/" not in rest:
        return rest, ""
    bucket, key = rest.split("/", 1)
    return bucket, key

if __name__ == "__main__":
    print(parse_s3_uri("s3://my-bucket/foo/bar.txt"))

3) aws-03-extract-username-from-arn.py
Problem:
  Given IAM user or role ARN, extract the username or role name (resource part).
Example:
  "arn:aws:iam::123456789012:user/alice" -> "alice"
  "arn:aws:iam::123456789012:role/deploy-role" -> "deploy-role"
Hint: resource part often like "user/<name>" or "role/<name>"
Solution:
#!/usr/bin/env python3
def extract_iam_name(arn):
    parsed = arn.split(":", 5)
    if len(parsed) < 6:
        return None
    resource = parsed[5]
    # resource may be "user/name" or "role/name" or "user/path/name"
    parts = resource.split("/")
    return parts[-1] if parts else None

if __name__ == "__main__":
    print(extract_iam_name("arn:aws:iam::123456789012:user/alice"))
    print(extract_iam_name("arn:aws:iam::123456789012:role/deploy-role"))

4) aws-04-mask-access-keys.py
Problem:
  Mask AWS access keys in logs: replace the middle characters of any "AKIA..." like strings with X leaving first 4 and last 4 characters e.g. "AKIA1234567890ABCD" -> "AKIAXXXXXXX90ABCD" (keep total length same).
Example:
  "Found key AKIAAAAAAAAAAAAA in logs" -> masked
Hint: use regex to find AKIA[A-Z0-9]{8,} and replace keeping groups
Solution:
#!/usr/bin/env python3
import re

KEY_RE = re.compile(r"\b(AKIA|ASIA|ACCA|AGPA|AIDA|AROA|A3T)[A-Z0-9]{8,}\b")

def mask_key(key):
    # keep first 4 and last 4, mask middle with X
    if len(key) <= 8:
        return "X" * len(key)
    return key[:4] + "X" * (len(key) - 8) + key[-4:]

def mask_keys_in_text(text):
    def repl(m):
        return mask_key(m.group(0))
    return KEY_RE.sub(repl, text)

if __name__ == "__main__":
    s = "Credentials: AKIA1234567890EXAMPLE and other text"
    print(mask_keys_in_text(s))

5) aws-05-parse-tag-list.py
Problem:
  AWS often represents tags as list of dicts: [{"Key":"Name","Value":"web"},{"Key":"Env","Value":"prod"}].
  Convert this to a simple dict {"Name":"web","Env":"prod"} and handle duplicates by keeping last.
Example:
  -> {"Name":"web","Env":"prod"}
Hint: iterate and map Key->Value
Solution:
#!/usr/bin/env python3
def tags_list_to_dict(tags):
    out = {}
    for t in tags or []:
        k = t.get("Key")
        v = t.get("Value")
        if k is not None:
            out[k] = v
    return out

if __name__ == "__main__":
    tags = [{"Key":"Name","Value":"web"},{"Key":"Env","Value":"prod"}]
    print(tags_list_to_dict(tags))

--- INTERMEDIATE ---

6) aws-06-validate-arn.py
Problem:
  Validate whether a string looks like an AWS ARN (basic checks): starts with "arn:", has at least 6 components
Example:
  valid: "arn:aws:ec2:us-east-1:123456789012:instance/i-0123"
  invalid: "notarn:stuff"
Hint: split and minimal checks
Solution:
#!/usr/bin/env python3
def is_valid_arn(arn):
    if not isinstance(arn, str):
        return False
    parts = arn.split(":", 5)
    if len(parts) < 6:
        return False
    if parts[0] != "arn":
        return False
    # service must be present
    if not parts[2]:
        return False
    return True

if __name__ == "__main__":
    print(is_valid_arn("arn:aws:ec2:us-east-1:123456789012:instance/i-0123"))
    print(is_valid_arn("invalid"))

7) aws-07-sum-costs-csv.py
Problem:
  Given a CSV (list of rows) of Cost fields as strings, sum the "Cost" column robustly handling commas and dollar signs, returning Decimal total with two decimals.
Example:
  ["$1,234.56","2.50","bad"] -> 1237.06
Hint: Decimal + strip non-number characters except minus and dot
Solution:
#!/usr/bin/env python3
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import re

NUM_CLEAN_RE = re.compile(r"[^0-9\.\-]")

def parse_decimal(s):
    if s is None:
        raise InvalidOperation("None")
    s2 = NUM_CLEAN_RE.sub("", str(s))
    if s2 in ("", ".", "-", "-."):
        raise InvalidOperation("empty")
    return Decimal(s2)

def sum_costs(rows):
    total = Decimal("0")
    for r in rows:
        try:
            total += parse_decimal(r)
        except InvalidOperation:
            continue
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

if __name__ == "__main__":
    print(sum_costs(["$1,234.56","2.50","bad"]))  # 1237.06

8) aws-08-parse-iam-policy.py
Problem:
  Given an IAM policy JSON (string or object), extract all resource ARNs referenced in "Resource" fields across statements (handle string or list).
Example:
  policy with Resource "arn:aws:s3:::mybucket/*" -> list containing that ARN
Hint: traverse "Statement" entries, accept dict/list and handle missing keys
Solution:
#!/usr/bin/env python3
import json

def extract_resources_from_policy(policy):
    if isinstance(policy, str):
        policy = json.loads(policy)
    resources = []
    stmts = policy.get("Statement", [])
    if isinstance(stmts, dict):
        stmts = [stmts]
    for s in stmts:
        res = s.get("Resource")
        if res is None:
            continue
        if isinstance(res, str):
            resources.append(res)
        elif isinstance(res, list):
            resources.extend(res)
    return resources

if __name__ == "__main__":
    p = '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":"s3:GetObject","Resource":"arn:aws:s3:::mybucket/*"}]}'
    print(extract_resources_from_policy(p))

9) aws-09-extract-regions-from-arns.py
Problem:
  Given a list of ARNs, return a sorted list of unique regions used (ignore empty region fields).
Example:
  ["arn:aws:s3:::b","arn:aws:ec2:us-east-1:12:instance/i-1"] -> ["us-east-1"]
Hint: parse arn by splitting
Solution:
#!/usr/bin/env python3
def regions_from_arns(arns):
    regions = set()
    for a in arns:
        try:
            parts = a.split(":", 5)
            if len(parts) >= 4:
                r = parts[3]
                if r:
                    regions.add(r)
        except Exception:
            continue
    return sorted(regions)

if __name__ == "__main__":
    print(regions_from_arns(["arn:aws:s3:::b","arn:aws:ec2:us-east-1:12:instance/i-1"]))

10) aws-10-parse-iso8601-and-epoch.py
Problem:
  Convert AWS timestamp strings (ISO 8601 like "2021-06-01T12:34:56Z") to Unix epoch seconds, and also convert epoch seconds to ISO8601 in UTC.
Example:
  "2021-06-01T00:00:00Z" -> 1622505600
Hint: use datetime.datetime.strptime or fromisoformat careful with 'Z'
Solution:
#!/usr/bin/env python3
from datetime import datetime, timezone

def iso_to_epoch(iso_str):
    if iso_str.endswith("Z"):
        iso_str = iso_str[:-1] + "+00:00"
    dt = datetime.fromisoformat(iso_str)
    return int(dt.astimezone(timezone.utc).timestamp())

def epoch_to_iso(epoch):
    return datetime.fromtimestamp(int(epoch), tz=timezone.utc).isoformat().replace("+00:00", "Z")

if __name__ == "__main__":
    print(iso_to_epoch("2021-06-01T00:00:00Z"))
    print(epoch_to_iso(1622505600))

--- ADVANCED ---

11) aws-11-parse-size-strings.py
Problem:
  Parse AWS-like size strings (e.g., "10 GiB", "1024MB", "1TB") into bytes as integer. Accept case-insensitive units: B, KB, MB, GB, TB, KiB, MiB (support both decimal and binary where KiB=1024).
Example:
  "1 GiB" -> 1073741824
  "1.5GB" -> 1500000000
Hint: regex for number + unit, use decimal units (1KB=1000) unless KiB style
Solution:
#!/usr/bin/env python3
import re
from decimal import Decimal

SIZE_RE = re.compile(r"^\s*([+-]?\d+(?:\.\d+)?)\s*([KMGT]?i?B|B)?\s*$", re.IGNORECASE)

DECIMAL_MULT = {
    "B": 1,
    "KB": 10**3,
    "MB": 10**6,
    "GB": 10**9,
    "TB": 10**12,
}
BINARY_MULT = {
    "B": 1,
    "KIB": 1024**1,
    "MIB": 1024**2,
    "GIB": 1024**3,
    "TIB": 1024**4,
}

def parse_size_to_bytes(s):
    m = SIZE_RE.match(s or "")
    if not m:
        raise ValueError("Invalid size string")
    num = Decimal(m.group(1))
    unit = (m.group(2) or "B").upper()
    # Normalize unit (e.g., "GB" vs "GIB")
    if unit.endswith("IB"):
        mult = BINARY_MULT.get(unit)
    else:
        mult = DECIMAL_MULT.get(unit)
    if mult is None:
        raise ValueError("Unknown unit")
    return int((num * mult).to_integral_value(rounding="ROUND_HALF_UP"))

if __name__ == "__main__":
    print(parse_size_to_bytes("1 GiB"))
    print(parse_size_to_bytes("1.5GB"))

12) aws-12-parse-security-group-ports.py
Problem:
  Given a Security Group rule port spec string like "80", "1024-2048", "0-65535" or "", determine whether a given port (int) is allowed by the spec.
Example:
  spec "80,443,1000-2000" should allow 1500 and 80, but not 22
Hint: split by comma, parse ranges
Solution:
#!/usr/bin/env python3
def port_allowed(spec, port):
    if spec is None or spec.strip() == "":
        return False
    parts = [p.strip() for p in spec.split(",") if p.strip()]
    for p in parts:
        if "-" in p:
            a, b = p.split("-", 1)
            try:
                if int(a) <= port <= int(b):
                    return True
            except ValueError:
                continue
        else:
            try:
                if int(p) == port:
                    return True
            except ValueError:
                continue
    return False

if __name__ == "__main__":
    spec = "80,443,1000-2000"
    print(port_allowed(spec, 1500))  # True
    print(port_allowed(spec, 22))    # False

13) aws-13-find-overlapping-cidrs.py
Problem:
  Given a list of CIDR strings, detect if any two overlap (IPv4). Return pairs that overlap.
Example:
  ["10.0.0.0/16","10.0.1.0/24","192.0.2.0/24"] -> overlapping pair includes first two
Hint: use ipaddress module
Solution:
#!/usr/bin/env python3
import ipaddress
from itertools import combinations

def overlapping_cidr_pairs(cidrs):
    nets = []
    for c in cidrs:
        try:
            nets.append((c, ipaddress.ip_network(c, strict=False)))
        except ValueError:
            continue
    overlaps = []
    for (a_str, a_net), (b_str, b_net) in combinations(nets, 2):
        if a_net.overlaps(b_net):
            overlaps.append((a_str, b_str))
    return overlaps

if __name__ == "__main__":
    print(overlapping_cidr_pairs(["10.0.0.0/16","10.0.1.0/24","192.0.2.0/24"]))

14) aws-14-collect-resources-by-service.py
Problem:
  Group a list of ARNs by AWS service into a dict: {service: [resources...]}
Example:
  ["arn:aws:s3:::bucket","arn:aws:ec2:us-east-1:123:instance/i-1"] -> {"s3":["bucket"],"ec2":["instance/i-1"]}
Hint: parse ARN and group by 3rd component
Solution:
#!/usr/bin/env python3
from collections import defaultdict

def group_by_service(arns):
    out = defaultdict(list)
    for a in arns:
        parts = a.split(":", 5)
        if len(parts) >= 6:
            service = parts[2]
            resource = parts[5]
            out[service].append(resource)
    return dict(out)

if __name__ == "__main__":
    print(group_by_service(["arn:aws:s3:::bucket","arn:aws:ec2:us-east-1:123:instance/i-1"]))

15) aws-15-parse-presigned-url.py
Problem:
  Given an S3 presigned URL, extract bucket and key and expiry (if present as "X-Amz-Expires" param) and return (bucket,key,expires_seconds_or_None).
Example:
  URL "https://my-bucket.s3.amazonaws.com/foo.txt?X-Amz-Expires=3600" -> ("my-bucket","foo.txt",3600)
Hint: urlparse and parse_qs, S3 virtual-host style bucket in hostname or path-style
Solution:
#!/usr/bin/env python3
from urllib.parse import urlparse, parse_qs, unquote

def parse_s3_presigned(url):
    p = urlparse(url)
    qs = parse_qs(p.query)
    expires = None
    if "X-Amz-Expires" in qs:
        try:
            expires = int(qs["X-Amz-Expires"][0])
        except Exception:
            expires = None
    # host like my-bucket.s3.amazonaws.com or s3.amazonaws.com/my-bucket
    host_parts = p.hostname.split(".") if p.hostname else []
    bucket = None
    key = ""
    if host_parts and host_parts[0] and host_parts[0] != "s3":
        bucket = host_parts[0]
        key = p.path.lstrip("/")
    else:
        path_parts = p.path.lstrip("/").split("/", 1)
        if path_parts:
            bucket = path_parts[0]
            key = path_parts[1] if len(path_parts) > 1 else ""
    return bucket, unquote(key), expires

if __name__ == "__main__":
    u = "https://my-bucket.s3.amazonaws.com/foo.txt?X-Amz-Expires=3600"
    print(parse_s3_presigned(u))

--- PRACTICE & NEXT STEPS ---
- Save and run each script with example inputs in __main__.
- Convert these into unit tests (pytest) for test-driven practice.
- Extend tasks: parse CloudWatch log events (JSON), aggregate usage by tag, or write small CLIs to accept ARNs and return parsed results.
- If you want, I can:
  - produce these files packaged into a ZIP,
  - generate pytest tests for all functions,
  - add more DevOps-specific scenarios (CloudFormation logical resource parsing, ECS task ARNs, ECR image tags parsing, AWS Config resource identifiers).

Which would you like next?

