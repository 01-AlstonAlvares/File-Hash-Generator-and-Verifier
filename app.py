import hashlib
import os
import re
import difflib
from flask import Flask, render_template, request

app = Flask(__name__)

# Algorithm Validation Mapping
ALGO_CRITERIA = {"md5": 32, "sha1": 40, "sha256": 64, "sha512": 128}

def get_hash(file_data, algo="sha256"):
    """Core hashing engine with multi-algorithm support."""
    try:
        h = hashlib.new(algo)
        for chunk in iter(lambda: file_data.read(4096), b""):
            h.update(chunk)
        file_data.seek(0)
        return h.hexdigest()
    except ValueError:
        return "Unsupported Algorithm"

@app.route('/', methods=['GET', 'POST'])
def index():
    gen, ver, diff, batch, error = [None] * 5

    if request.method == 'POST':
        action = request.form.get('action')
        algo = request.form.get('algo', 'sha256')

        if action == 'generate':
            f = request.files.get('file')
            if f: gen = {"hash": get_hash(f, algo), "algo": algo}

        elif action == 'verify':
            f = request.files.get('file')
            user_hash = request.form.get('target_hash', '').strip()
            # Validator Step
            expected_len = ALGO_CRITERIA.get(algo)
            if not re.match(rf"^[a-fA-F0-9]{{{expected_len}}}$", user_hash):
                error = f"Invalid {algo.upper()} format. Expected {expected_len} hex characters."
            elif f:
                calc = get_hash(f, algo)
                ver = {"match": calc.lower() == user_hash.lower(), "calc": calc}

        elif action == 'compare':
            f1, f2 = request.files.get('file1'), request.files.get('file2')
            if f1 and f2:
                t1 = f1.read().decode('utf-8', errors='ignore').splitlines()
                t2 = f2.read().decode('utf-8', errors='ignore').splitlines()
                diff = list(difflib.ndiff(t1, t2))

        elif action == 'batch':
            path = request.form.get('dir_path')
            if os.path.exists(path):
                batch = []
                for r, d, fs in os.walk(path):
                    for n in fs:
                        with open(os.path.join(r, n), "rb") as f:
                            batch.append({"file": n, "hash": get_hash(f, algo)})

    return render_template('index.html', gen=gen, ver=ver, diff=diff, batch=batch, error=error)

if __name__ == '__main__':
    app.run(debug=True)