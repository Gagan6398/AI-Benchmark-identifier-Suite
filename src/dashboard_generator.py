"""
Dashboard Generator Module
Creates an interactive dashboard to view all benchmark reports
"""

import os
import json
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime
import glob


class DashboardGenerator:
    """Generate interactive dashboard for viewing benchmark reports"""
    
    def __init__(self, results_dir: str = "./results"):
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(exist_ok=True)
    
    def _find_all_reports(self) -> Dict[str, List[Path]]:
        """Find all benchmark reports in results directory"""
        reports = {
            'json': [],
            'csv': [],
            'html': [],
            'images': []
        }
        
        # Find JSON reports
        reports['json'] = sorted(self.results_dir.glob("benchmark_results_*.json"), reverse=True)
        
        # Find CSV reports
        reports['csv'] = sorted(self.results_dir.glob("benchmark_results_*.csv"), reverse=True)
        
        # Find HTML reports
        reports['html'] = sorted(self.results_dir.glob("benchmark_report_*.html"), reverse=True)
        
        # Find images
        reports['images'] = sorted(self.results_dir.glob("*.png"), reverse=True)
        
        return reports
    
    def _get_report_summary(self, json_path: Path) -> Dict[str, Any]:
        """Extract summary from JSON report"""
        try:
            with open(json_path, 'r') as f:
                data = json.load(f)
            
            results = data.get('results', [])
            if not results:
                return None
            
            models = list(set([r['model_name'] for r in results]))
            avg_latency = sum([r['latency_mean'] for r in results]) / len(results)
            avg_throughput = sum([r['throughput'] for r in results]) / len(results)
            
            return {
                'timestamp': data.get('timestamp', 'Unknown'),
                'num_benchmarks': len(results),
                'models': models,
                'avg_latency': avg_latency,
                'avg_throughput': avg_throughput
            }
        except Exception as e:
            print(f"Error reading {json_path}: {e}")
            return None
    
    def generate_dashboard(self) -> str:
        """Generate interactive dashboard HTML"""
        reports = self._find_all_reports()
        
        # Get summaries for each JSON report
        summaries = []
        for json_file in reports['json']:
            summary = self._get_report_summary(json_file)
            if summary:
                summary['json_file'] = json_file.name
                # Find corresponding HTML report
                timestamp = json_file.stem.replace('benchmark_results_', '')
                html_file = self.results_dir / f"benchmark_report_{timestamp}.html"
                summary['html_file'] = html_file.name if html_file.exists() else None
                summaries.append(summary)
        
        # Group images by timestamp
        image_groups = {}
        for img in reports['images']:
            # Extract timestamp from filename
            parts = img.stem.split('_')
            if len(parts) >= 3:
                timestamp = '_'.join(parts[-2:])
                if timestamp not in image_groups:
                    image_groups[timestamp] = []
                image_groups[timestamp].append(img.name)
        
        dashboard_html = self._create_dashboard_html(summaries, image_groups, reports)
        
        # Save dashboard
        output_path = self.results_dir / "dashboard.html"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(dashboard_html)
        
        print(f"\nInteractive dashboard created: {output_path}")
        return str(output_path)
    
    def _create_dashboard_html(self, summaries: List[Dict], 
                               image_groups: Dict, reports: Dict) -> str:
        """Create the dashboard HTML content"""
        
        # Generate report cards HTML
        report_cards_html = ""
        for idx, summary in enumerate(summaries):
            models_str = ", ".join(summary['models'][:3])
            if len(summary['models']) > 3:
                models_str += f" (+{len(summary['models']) - 3} more)"
            
            html_link = f"<a href='{summary['html_file']}' target='_blank'>View Report</a>" if summary['html_file'] else ""
            json_link = f"<a href='{summary['json_file']}' download>Download JSON</a>"
            
            report_cards_html += f"""
            <div class="report-card" data-index="{idx}">
                <div class="report-header">
                    <h3>Benchmark Report #{idx + 1}</h3>
                    <span class="timestamp">{summary['timestamp']}</span>
                </div>
                <div class="report-stats">
                    <div class="stat">
                        <span class="stat-label">Benchmarks</span>
                        <span class="stat-value">{summary['num_benchmarks']}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">Avg Latency</span>
                        <span class="stat-value">{summary['avg_latency']:.2f} ms</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">Avg Throughput</span>
                        <span class="stat-value">{summary['avg_throughput']:.2f} /s</span>
                    </div>
                </div>
                <div class="report-models">
                    <strong>Models:</strong> {models_str}
                </div>
                <div class="report-actions">
                    {html_link}
                    {json_link}
                    <button onclick="showImages('{summary['timestamp']}')" class="btn-images">View Charts</button>
                </div>
            </div>
            """
        
        # Generate images gallery
        images_html = ""
        for timestamp, images in image_groups.items():
            images_list = "".join([f'<img src="{img}" alt="{img}" class="gallery-image">' for img in images])
            images_html += f"""
            <div id="gallery-{timestamp}" class="image-gallery" style="display: none;">
                <h3>Charts for {timestamp}</h3>
                <div class="gallery-grid">
                    {images_list}
                </div>
                <button onclick="closeGallery()" class="btn-close">Close</button>
            </div>
            """
        
        # Statistics summary
        total_reports = len(summaries)
        total_benchmarks = sum([s['num_benchmarks'] for s in summaries])
        all_models = list(set([m for s in summaries for m in s['models']]))
        
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Benchmark Dashboard - AI Model Performance</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
        }}
        
        .header {{
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 30px;
            text-align: center;
        }}
        
        .header h1 {{
            color: #2d3748;
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            color: #718096;
            font-size: 1.1em;
        }}
        
        .stats-bar {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-box {{
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            text-align: center;
        }}
        
        .stat-box h2 {{
            font-size: 2.5em;
            color: #667eea;
            margin-bottom: 5px;
        }}
        
        .stat-box p {{
            color: #718096;
            text-transform: uppercase;
            font-size: 0.85em;
            letter-spacing: 1px;
        }}
        
        .reports-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 25px;
            margin-bottom: 30px;
        }}
        
        .report-card {{
            background: white;
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s, box-shadow 0.3s;
            cursor: pointer;
        }}
        
        .report-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.2);
        }}
        
        .report-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 2px solid #e2e8f0;
        }}
        
        .report-header h3 {{
            color: #2d3748;
            font-size: 1.3em;
        }}
        
        .timestamp {{
            color: #718096;
            font-size: 0.85em;
            background: #f7fafc;
            padding: 5px 12px;
            border-radius: 20px;
        }}
        
        .report-stats {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-bottom: 20px;
        }}
        
        .stat {{
            text-align: center;
            padding: 12px;
            background: #f7fafc;
            border-radius: 8px;
        }}
        
        .stat-label {{
            display: block;
            color: #718096;
            font-size: 0.75em;
            text-transform: uppercase;
            margin-bottom: 5px;
            letter-spacing: 0.5px;
        }}
        
        .stat-value {{
            display: block;
            color: #2d3748;
            font-size: 1.3em;
            font-weight: bold;
        }}
        
        .report-models {{
            margin-bottom: 20px;
            padding: 12px;
            background: #edf2f7;
            border-radius: 8px;
            color: #4a5568;
            font-size: 0.9em;
        }}
        
        .report-actions {{
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }}
        
        .report-actions a,
        .report-actions button {{
            flex: 1;
            min-width: 100px;
            padding: 10px 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-decoration: none;
            border: none;
            border-radius: 6px;
            text-align: center;
            cursor: pointer;
            transition: opacity 0.3s;
            font-size: 0.9em;
        }}
        
        .report-actions a:hover,
        .report-actions button:hover {{
            opacity: 0.9;
        }}
        
        .btn-images {{
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%) !important;
        }}
        
        .image-gallery {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.95);
            z-index: 1000;
            padding: 40px;
            overflow-y: auto;
        }}
        
        .image-gallery h3 {{
            color: white;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2em;
        }}
        
        .gallery-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .gallery-image {{
            width: 100%;
            border-radius: 8px;
            box-shadow: 0 4px 15px rgba(255,255,255,0.1);
        }}
        
        .btn-close {{
            display: block;
            margin: 20px auto;
            padding: 15px 40px;
            background: white;
            color: #2d3748;
            border: none;
            border-radius: 8px;
            font-size: 1.1em;
            cursor: pointer;
            transition: transform 0.3s;
        }}
        
        .btn-close:hover {{
            transform: scale(1.05);
        }}
        
        .no-reports {{
            background: white;
            padding: 60px;
            text-align: center;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }}
        
        .no-reports h2 {{
            color: #718096;
            margin-bottom: 20px;
        }}
        
        .no-reports p {{
            color: #a0aec0;
        }}
        
        .footer {{
            text-align: center;
            color: white;
            margin-top: 40px;
            padding: 20px;
            opacity: 0.8;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 AI Benchmark Dashboard</h1>
            <p>Interactive view of all benchmark reports</p>
        </div>
        
        <div class="stats-bar">
            <div class="stat-box">
                <h2>{total_reports}</h2>
                <p>Total Reports</p>
            </div>
            <div class="stat-box">
                <h2>{total_benchmarks}</h2>
                <p>Total Benchmarks</p>
            </div>
            <div class="stat-box">
                <h2>{len(all_models)}</h2>
                <p>Unique Models</p>
            </div>
            <div class="stat-box">
                <h2>{len(reports['images'])}</h2>
                <p>Charts Generated</p>
            </div>
        </div>
        
        {'<div class="reports-grid">' + report_cards_html + '</div>' if summaries else '<div class="no-reports"><h2>No reports yet</h2><p>Run benchmarks to generate reports</p></div>'}
        
        {images_html}
        
        <div class="footer">
            <p>AI Model Performance Benchmarking Suite v1.0</p>
            <p>Dashboard generated on {datetime.now().strftime("%B %d, %Y at %H:%M:%S")}</p>
        </div>
    </div>
    
    <script>
        function showImages(timestamp) {{
            // Hide all galleries
            document.querySelectorAll('.image-gallery').forEach(g => g.style.display = 'none');
            // Show selected gallery
            const gallery = document.getElementById('gallery-' + timestamp);
            if (gallery) {{
                gallery.style.display = 'block';
            }}
        }}
        
        function closeGallery() {{
            document.querySelectorAll('.image-gallery').forEach(g => g.style.display = 'none');
        }}
        
        // Close gallery on Esc key
        document.addEventListener('keydown', function(e) {{
            if (e.key === 'Escape') {{
                closeGallery();
            }}
        }});
    </script>
</body>
</html>
"""
        return html
