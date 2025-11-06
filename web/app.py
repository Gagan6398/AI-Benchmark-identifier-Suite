"""
Web Platform for AI Model Benchmarking
Browse and share benchmark results online
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime
from pathlib import Path
import sqlite3

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = Path('web/uploads')
DATABASE = 'web/benchmarks.db'
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size


def init_db():
    """Initialize the database"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS benchmarks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            user_name TEXT,
            device_name TEXT,
            gpu_name TEXT,
            model_name TEXT,
            batch_size INTEGER,
            precision TEXT,
            latency_mean REAL,
            latency_p95 REAL,
            throughput REAL,
            memory_peak REAL,
            power_draw REAL,
            energy_consumed REAL,
            platform TEXT,
            cpu_info TEXT,
            total_memory INTEGER,
            submitted_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    c.execute('''
        CREATE INDEX IF NOT EXISTS idx_model ON benchmarks(model_name)
    ''')
    
    c.execute('''
        CREATE INDEX IF NOT EXISTS idx_gpu ON benchmarks(gpu_name)
    ''')
    
    conn.commit()
    conn.close()


@app.route('/')
def index():
    """Main page - Browse benchmarks"""
    return render_template('index.html')


@app.route('/api/benchmarks', methods=['GET'])
def get_benchmarks():
    """Get all benchmarks with optional filtering"""
    model = request.args.get('model')
    gpu = request.args.get('gpu')
    limit = request.args.get('limit', 100, type=int)
    
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    query = 'SELECT * FROM benchmarks WHERE 1=1'
    params = []
    
    if model:
        query += ' AND model_name = ?'
        params.append(model)
    
    if gpu:
        query += ' AND gpu_name LIKE ?'
        params.append(f'%{gpu}%')
    
    query += ' ORDER BY submitted_at DESC LIMIT ?'
    params.append(limit)
    
    c.execute(query, params)
    rows = c.fetchall()
    
    benchmarks = [dict(row) for row in rows]
    conn.close()
    
    return jsonify(benchmarks)


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get statistics about benchmarks"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Total benchmarks
    c.execute('SELECT COUNT(*) FROM benchmarks')
    total = c.fetchone()[0]
    
    # Unique models
    c.execute('SELECT COUNT(DISTINCT model_name) FROM benchmarks')
    models = c.fetchone()[0]
    
    # Unique GPUs
    c.execute('SELECT COUNT(DISTINCT gpu_name) FROM benchmarks WHERE gpu_name IS NOT NULL')
    gpus = c.fetchone()[0]
    
    # Recent submissions
    c.execute('SELECT COUNT(*) FROM benchmarks WHERE date(submitted_at) = date("now")')
    today = c.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total_benchmarks': total,
        'unique_models': models,
        'unique_gpus': gpus,
        'submissions_today': today
    })


@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    """Get top performing configurations"""
    metric = request.args.get('metric', 'throughput')
    model = request.args.get('model')
    
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    order = 'DESC' if metric in ['throughput'] else 'ASC'
    
    query = f'''
        SELECT 
            device_name,
            gpu_name,
            model_name,
            batch_size,
            precision,
            latency_mean,
            throughput,
            memory_peak,
            power_draw
        FROM benchmarks
        WHERE {metric} IS NOT NULL
    '''
    
    params = []
    if model:
        query += ' AND model_name = ?'
        params.append(model)
    
    query += f' ORDER BY {metric} {order} LIMIT 50'
    
    c.execute(query, params)
    rows = c.fetchall()
    
    leaderboard = [dict(row) for row in rows]
    conn.close()
    
    return jsonify(leaderboard)


@app.route('/api/submit', methods=['POST'])
def submit_benchmark():
    """Submit benchmark results"""
    if 'file' in request.files:
        # JSON file upload
        file = request.files['file']
        if file.filename.endswith('.json'):
            data = json.load(file)
        else:
            return jsonify({'error': 'Invalid file format'}), 400
    else:
        # Direct JSON data
        data = request.json
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    # Extract metadata
    user_name = data.get('user_name', 'Anonymous')
    device_name = data.get('device_name', 'Unknown')
    
    # Process results
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    results = data.get('results', [])
    inserted = 0
    
    for result in results:
        try:
            c.execute('''
                INSERT INTO benchmarks (
                    timestamp, user_name, device_name, gpu_name, model_name,
                    batch_size, precision, latency_mean, latency_p95,
                    throughput, memory_peak, power_draw, energy_consumed,
                    platform, cpu_info, total_memory
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data.get('timestamp', datetime.now().isoformat()),
                user_name,
                device_name,
                result.get('gpu_name'),
                result.get('model_name'),
                result.get('batch_size'),
                result.get('precision'),
                result.get('latency_mean'),
                result.get('latency_p95'),
                result.get('throughput'),
                result.get('memory_peak'),
                result.get('power_draw_mean'),
                result.get('energy_consumed'),
                data.get('platform'),
                data.get('cpu_info'),
                data.get('total_memory')
            ))
            inserted += 1
        except Exception as e:
            print(f"Error inserting result: {e}")
    
    conn.commit()
    conn.close()
    
    return jsonify({
        'success': True,
        'inserted': inserted,
        'message': f'Successfully submitted {inserted} benchmark(s)'
    })


@app.route('/api/models', methods=['GET'])
def get_models():
    """Get list of available models"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    c.execute('SELECT DISTINCT model_name FROM benchmarks WHERE model_name IS NOT NULL ORDER BY model_name')
    models = [row[0] for row in c.fetchall()]
    
    conn.close()
    return jsonify(models)


@app.route('/api/gpus', methods=['GET'])
def get_gpus():
    """Get list of GPUs"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    c.execute('SELECT DISTINCT gpu_name FROM benchmarks WHERE gpu_name IS NOT NULL ORDER BY gpu_name')
    gpus = [row[0] for row in c.fetchall()]
    
    conn.close()
    return jsonify(gpus)


@app.route('/download')
def download_tool():
    """Download the benchmarking tool"""
    return render_template('download.html')


@app.route('/docs')
def documentation():
    """Documentation page"""
    return render_template('docs.html')


@app.route('/api/export', methods=['GET'])
def export_data():
    """Export all benchmarks as CSV"""
    import csv
    from io import StringIO
    
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    c.execute('SELECT * FROM benchmarks ORDER BY submitted_at DESC')
    rows = c.fetchall()
    
    output = StringIO()
    if rows:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys())
        writer.writeheader()
        for row in rows:
            writer.writerow(dict(row))
    
    conn.close()
    
    return jsonify({
        'data': output.getvalue(),
        'filename': f'benchmarks_export_{datetime.now().strftime("%Y%m%d")}.csv'
    })


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
