# 4-scripting

## Task 4 – Scripting

This repository contains Bash and Python scripts that accept a user's name as a command-line argument and print a greeting along with the current date and time based on the system timezone.

## 1. Bash Script

**File:** `hello.sh`

Bash is an interpreted scripting language. It is executed by the Bash interpreter and does not require compilation.

**How to run:**

First, provide execute permission:

```bash
chmod +x hello.sh
```

Execute the script:

```bash
./hello.sh Julianne
```

Alternatively, run it directly using Bash:

```bash
bash hello.sh Julianne
```

## 2. Python Script

**File:** `hello.py`

Python is an interpreted programming language. It is executed using the Python interpreter and does not require manual compilation.

**How to run:**

```bash
python3 hello.py Julianne
```

## 3. Sample Output

Both scripts produce the following output format:

```text
Hello Julianne, right now the time is 2026-12-17 07:51:03 EST (-0500)
```

The actual date, time and timezone will depend on the system's current timezone.

## 4. Timezone Handling

- **Bash:** Uses the `date` command to obtain the current date, time, timezone abbreviation and UTC offset. It respects the system timezone and the `TZ` environment variable.
- **Python:** Uses `datetime.now().astimezone()` to obtain the current timezone-aware date and time.

## 5. Repository Files

- `hello.sh` – Bash implementation.
- `hello.py` – Python implementation.
- `README.md` – Project description and execution instructions.
