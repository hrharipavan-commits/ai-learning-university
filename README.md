# AI Learning University

A free, original, hands-on course that goes from "what does a computer do?" to a safe AI agent. By Hari Pavan.

You read a short lesson, predict what code prints, write your own, repair a broken program, take a quiz and explain the idea in your own words. XP rewards proof, not clicks.

## What is inside

| Part | Contents |
|---|---|
| The course app | 52 interactive lessons and 7 boss battles, 42 coding drills, timed mock tests and 133 concept cards. Python runs in the browser. Nothing to install |
| `labs/` | Five labs with LangChain, LangGraph, MCP, DuckDB and scikit-learn. No API key needed |
| `downloads/` | Master blueprint, handbook, Excel progress tracker, lab pack |
| `source/` | The lessons as plain text, the curriculum, and the program that tests them |

The full plan has 33 schools, 383 lessons and 36 projects. Lessons marked **Ready** in the app are written. The others are planned.

## Run it

Any static web host works. There is no build step and no server.

```
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` by double-click will not work, because browsers block the data file.

**Deploy**
- GitHub Pages: Settings, Pages, Deploy from a branch, `main`, `/ (root)`.
- Vercel or Netlify: import this repository, choose no framework, leave the build command empty and set the output folder to `.`

## Change a lesson

Edit a file in `source/lessons/`, then run `python source/gen.py`. It runs every exercise and stops if a model answer fails or a starter passes. Then it writes `course.json`.

## Good to know

- Progress is saved in the visitor's own browser. Use My record to restore a backup or copy a summary.
- The answers are in `course.json`, so this is for learning, not for supervised exams.
- Python comes from the Pyodide project through jsDelivr, so the first run needs the internet.
- XP, levels and badges belong to this course. They are not a recognised qualification.

Built with the help of Claude.
