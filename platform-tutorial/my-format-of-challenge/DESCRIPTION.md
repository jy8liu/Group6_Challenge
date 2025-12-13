If you have played in cybersecurity capture-the-flag (CTF) events before or have self-studied cybersecurity on pwn.college

, you may already be familiar with how CTF challenges work: you start the challenge or access the challenge environment however it's hosted, and then you do what is hinted at in the challenge to get a string of pre-set or random text — the "flag" — to submit for points.

There are a variety of CTF challenge categories out there, such as reverse engineering, binary/server exploitation, web security, cryptography, etc. But most CTF challenges do not really cover programming/software development apart from any scripts you may write to help solve a specific challenge. This is to be expected since CTF events are grounded in testing advanced cybersecurity skills.

We aim to take the CTF concept to create challenges that are grounded in the software engineering experience, creating a scenario‑driven, gamified learning environment that can be delivered at scale. And so, a majority of challenges on Codesafe will involve writing and modifying provided code in the VSCode workspace to complete the given tasks of a challenge, running the provided test cases through a checker Python executable, and getting the flag in the terminal once you have successfully completed the challenge.

You will always be working in the /challenge folder of the environment (unless a challenge explicitly states otherwise). You may want to set your VSCode workspace to only load this folder. Revisit the first tutorial challenge if needed!

If your left sidebar in VSCode shows only the /challenge folder, you will see:

    backup/ – Contains a non-writable copy of the original provided code. You can copy its contents into your working file if you need to start over.

    checker – The Python executable you will run to check your solution. Always execute it using:

    $ ./checker

    You may not be able to read this file in VSCode; in some challenges, being able to read the checker would reveal the intended solution.

    DESCRIPTION.md – The page you are reading right now.

    modify_me.py – The file you will modify to complete the challenge. Its name may vary across challenges.

🔐 Challenge Scenario: The Curious Config Leak

You’ve been given a small Python component from a fictional application. The original developer believed that storing sensitive values inside a Python class — instead of a config file — would keep them safe from attackers.

Unfortunately, a subtle logic flaw causes the supposedly “hidden” secret to leak through one of the class’s public behaviors.

Your task is to read and modify the provided code in modify_me.py, interacting with the Config-like object only through its intended interface, to discover the secret value (the “master key”). You cannot read the variable directly, and the class does not intentionally return the secret — but its behavior reveals more than the developer expected.

This challenge is intentionally simple from a security perspective: the goal is to introduce you to thinking like an adversary. Even with no binary exploitation, no cryptography, and no system-level tricks, insecure logic can still expose sensitive information.

Your mission:
Use the information the class does give you to determine the information it was supposed to hide. When you believe you have extracted the secret correctly, run the checker:

$ cd /challenge
$ ./checker

If your logic successfully reveals the hidden value, the checker will reward you with the flag.
📌 IMPORTANT NOTE

VSCode will not automatically refresh when you move to a new challenge. You must close your current workspace tab and reopen a fresh one when starting a new challenge.