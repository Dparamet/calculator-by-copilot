import sys

try:
    from flask import Flask, render_template, request, jsonify
    import requests
except Exception:
    print("Missing required packages: Flask and requests.")
    print("Install them with: python -m pip install -r temperature_checker/requirements.txt")
    sys.exit(1)


app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/weather")
def weather():
    """Return current temperature for a city using wttr.in (no API key).

    Query param: city (string)
    Returns JSON: { city, temp_c, desc }
    """
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"error": "missing 'city' parameter"}), 400

    try:
        # Using wttr.in simple JSON output (no API key required)
        url = f"https://wttr.in/{requests.utils.requote_uri(city)}?format=j1"
        resp = requests.get(url, timeout=8)
        resp.raise_for_status()
        data = resp.json()

        # Extract current temperature and description
        current = data.get("current_condition")
        if not current:
            raise ValueError("unexpected API response")
        current = current[0]
        temp_c = current.get("temp_C")
        desc_list = current.get("weatherDesc") or []
        desc = desc_list[0].get("value") if desc_list else ""

        return jsonify({"city": city, "temp_c": temp_c, "desc": desc})

    except Exception as e:
        return jsonify({"error": "failed to fetch weather", "details": str(e)}), 500


if __name__ == "__main__":
    # Run locally on port 5000
    app.run(host="0.0.0.0", port=5000, debug=True)
