# Temperature checker (basic Flask site)

This is a minimal Python + Flask website that lets you check the current temperature for a city.

Quick start (Windows PowerShell):

```powershell
python -m pip install -r requirements.txt
python app.py
# Open http://localhost:5000 in your browser
```

How it works:
- The UI is at `/` (template `templates/index.html`).
- The server endpoint `/weather?city=CityName` calls `wttr.in` to fetch current temperature (no API key required).

Notes:
- This is a simple demo. For production or more accurate data consider using a paid weather API and add caching.

## What it is

This small project provides a desktop GUI where you can play Rock, Paper, Scissors against a computer. It tracks player and computer scores and includes Restart and Quit controls.

## How to run

Make sure you have Python installed (3.7+ recommended) with Tkinter support. From the project folder run:

```powershell
python "rock_paper_scissors.py"
```

Controls:
- Click Rock / Paper / Scissors to play.
- Restart resets the scores.
- Quit closes the app.

## Files

- `rock_paper_scissors.py` — main GUI game script

## License

This repo has no license file by default. If you want to publish under an open-source license, tell me which one and I can add it.
Simple Rock-Paper-Scissors game implemented with a Tkinter GUI.

## What it is

This small project provides a desktop GUI where you can play Rock, Paper, Scissors against a computer. It tracks player and computer scores and includes Restart and Quit controls.

## How to run

Make sure you have Python installed (3.7+ recommended) with Tkinter support. From the project folder run:

```powershell
python "rock_paper_scissors.py"
```

Controls:
- Click Rock / Paper / Scissors to play.
- Restart resets the scores.
- Quit closes the app.

## Files

- `rock_paper_scissors.py` — main GUI game script

## License

This repo has no license file by default. If you want to publish under an open-source license, tell me which one and I can add it.
 
## Calculator GUI

A small Tkinter-based calculator app is provided in `calculator.py`.

How to run (Windows PowerShell):

```powershell
python "calculator.py"
```

Controls:
- Click digits and operators or use your keyboard.
- `C` clears the display, `Backspace` removes the last character, `Enter` evaluates.

