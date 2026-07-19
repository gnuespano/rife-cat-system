from flask import Flask, render_template, request, jsonify, send_file
from rife_generator import RifeFrequencyGenerator

app = Flask(__name__)
gen = RifeFrequencyGenerator()

@app.route('/')
def index():
    categories = {}
    for cat, presets in gen.rife_database.items():
        categories[cat] = list(presets.keys())
    return render_template('index.html', categories=categories)

@app.route('/api/categories')
def get_categories():
    return jsonify(gen.rife_database)

@app.route('/api/play', methods=['POST'])
def play_frequencies():
    data = request.json
    frequencies = data.get('frequencies', [440])
    # A reprodução real acontece no navegador; apenas retornamos a lista
    return jsonify({"status": "playing", "frequencies": frequencies})

@app.route('/api/preset', methods=['POST'])
def run_preset():
    data = request.json
    category = data.get('category')
    preset = data.get('preset')
    
    if category in gen.rife_database and preset in gen.rife_database[category]:
        frequencies = gen.rife_database[category][preset]
        return jsonify({"status": "playing", "frequencies": frequencies})
    
    return jsonify({"status": "error", "message": "Preset não encontrado"}), 404

@app.route('/api/stop', methods=['POST'])
def stop():
    # O cliente vai parar o áudio local
    return jsonify({"status": "stopped"})

@app.route('/api/export', methods=['POST'])
def export_wav():
    data = request.json
    frequencies = data.get('frequencies', [440])
    duration = data.get('duration', 60)
    wave_type = data.get('wave_type', 'sine')
    
    buf = gen.export_wav(frequencies, duration, wave_type)
    return send_file(
        buf,
        mimetype='audio/wav',
        as_attachment=True,
        download_name='rife_frequencies.wav'
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)