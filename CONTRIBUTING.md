# Contributing

Thank you for helping. You do not need to be a programmer: telling us where a lesson confused you is one of the most useful things you can do.

## Licence first

This repository **has no open-source licence yet**. Until one is added, please send issues and not pull requests, so that nobody's rights are unclear.

## Good ways to help now

- **Report a mistake** in a lesson, quiz or model answer.
- **Say where you got stuck**, and what you expected.
- **Test a lab** on your computer, and tell us your system and Python version.
- **Report an accessibility problem**, such as something a keyboard or screen reader cannot reach.

Use the forms under **Issues, New issue**. Look through the open issues first.

## How lessons work

- Lessons are plain text in `source/lessons/`. `course.json` is made from them, so never edit it by hand.
- Keep lesson ids and drill titles the same. Saved progress depends on them.
- Write for someone new: short sentences, and explain a term the first time.
- Use your own words and examples. Do not paste text from books or other courses.

## Test a change

```
python source/gen.py
pip install -r labs/requirements.txt
cd labs/lab05_data_leak && LAB=solution python -m pytest -q
```

`gen.py` runs every exercise. It stops if a model answer fails or a starter already passes. GitHub runs the same checks on every push.

On Windows PowerShell, set the variable first: `$env:LAB="solution"`.

## Be kind

Assume good intent, and talk about the work and not the person.
