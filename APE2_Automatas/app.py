from flask import Flask, render_template, request, jsonify
import funciones

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generar-cadenas', methods=['POST'])
def api_generar_cadenas():
    try:
        data = request.json
        alfabeto = [s.strip() for s in data['alfabeto'].split(',')]
        max_len = int(data['max_len'])
        resultado = funciones.generar_cadenas(alfabeto, max_len)
        return jsonify({'success': True, 'resultado': resultado})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/pertenencia', methods=['POST'])
def api_pertenencia():
    try:
        data = request.json
        cadena = data['cadena']
        lenguaje = [s.strip() for s in data['lenguaje'].split(',')]
        resultado = funciones.pertenece(cadena, lenguaje)
        return jsonify({'success': True, 'resultado': resultado})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/union', methods=['POST'])
def api_union():
    try:
        data = request.json
        L1 = [s.strip() for s in data['L1'].split(',')]
        L2 = [s.strip() for s in data['L2'].split(',')]
        resultado = funciones.union(L1, L2)
        return jsonify({'success': True, 'resultado': resultado})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/concatenacion', methods=['POST'])
def api_concatenacion():
    try:
        data = request.json
        L1 = [s.strip() for s in data['L1'].split(',')]
        L2 = [s.strip() for s in data['L2'].split(',')]
        resultado = funciones.concatenacion(L1, L2)
        return jsonify({'success': True, 'resultado': resultado})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/kleene-star', methods=['POST'])
def api_kleene_star():
    try:
        data = request.json
        L = [s.strip() for s in data['L'].split(',')]
        max_iter = int(data['max_iter'])
        resultado = funciones.kleene_star(L, max_iter)
        return jsonify({'success': True, 'resultado': resultado})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/kleene-plus', methods=['POST'])
def api_kleene_plus():
    try:
        data = request.json
        L = [s.strip() for s in data['L'].split(',')]
        max_iter = int(data['max_iter'])
        resultado = funciones.kleene_plus(L, max_iter)
        return jsonify({'success': True, 'resultado': resultado})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/crecimiento', methods=['POST'])
def api_crecimiento():
    try:
        data = request.json
        L = [s.strip() for s in data['L'].split(',')]
        resultado = funciones.analizar_crecimiento(L)
        return jsonify({'success': True, 'resultado': resultado})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
