# Firewall Simulator

A small command-line program in Python that simulates a **port allow-list**, the simplest idea behind a firewall: some ports are allowed, everything else is not.

I built it in October 2026 as my first cybersecurity project, while learning Python. It is deliberately small, and the limitations are listed below.

## What it does

The program keeps a list of allowed ports (it starts with **80** and **443**). From a text menu you can:

| Option | Action |
|---|---|
| 1 | Check whether a port is allowed |
| 2 | Allow a port |
| 3 | Disallow a port |
| 4 | Exit |

## How to run it

Requires Python 3.

```
firewallsimulator.py
```

Type 1, 2, 3 or 4 to choose an option, then enter a port number when asked.

## Example session

```
Hello what would you like to do
1. Check a port
2. Allow a port
3. Disallow a port
4. Exit
what option would you like to use?: 1
what port would you like to check?: 80
Port is allowed

what option would you like to use?: 1
what port would you like to check?: 21
Port is not allowed

what option would you like to use?: 2
what port would you like to allow?: 8080
[80, 443, 8080]
```

## How it works

- `allowed_ports` is a Python list holding the currently allowed ports.
- `check_port()` looks a port up in that list.
- `allow_port()` adds a port if it is not already there.
- `disallow_port()` removes a port if it is there.
- A `while True` loop shows the menu until the user chooses Exit.

## What it can't do yet

This is a learning project, not a real firewall.

- **Ports only.** There is no protocol (TCP/UDP), direction (inbound/outbound), or source/destination address.
- **One list, not rules.** Real firewalls use ordered rules where the first match wins, and usually deny by default.
- **Nothing is saved.** Changes are lost when the program closes.
- **Weak input handling.** Typing something that is not a number crashes it, and it does not check that a port is in the valid range (1-65535).
- **Unused data.** The `services` dictionary (for example 443 = HTTPS) is defined but not used yet.

## What I would improve next

1. Handle bad input without crashing (`try` / `except`)
2. Show the service name when checking a port
3. Save and load rules from a file
4. Log every allow/deny decision with a timestamp
5. Replace the single list with ordered rules (action, protocol, port) and a default-deny policy

## What I learned

How to structure a program with functions and a menu loop, how lists and dictionaries behave, and why a list of ports is not the same thing as a real firewall rule set.
