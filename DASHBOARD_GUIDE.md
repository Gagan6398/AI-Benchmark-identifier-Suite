# 📊 Interactive Dashboard Guide

## Overview

The Interactive Dashboard provides a beautiful, easy-to-use interface for viewing all your benchmark reports in one place. No more searching through files!

## Features

### 🎯 At a Glance Statistics
- Total number of reports
- Total benchmarks run
- Unique models tested
- Charts generated

### 📈 Report Cards
Each report is displayed as an interactive card showing:
- **Timestamp**: When the benchmark was run
- **Number of Benchmarks**: How many configurations tested
- **Average Latency**: Mean latency across all benchmarks
- **Average Throughput**: Mean throughput across all benchmarks
- **Models Tested**: Which models were benchmarked

### 🎨 Interactive Actions
For each report, you can:
- **View Report**: Opens the detailed HTML report in a new tab
- **Download JSON**: Downloads the raw JSON data
- **View Charts**: Opens a beautiful gallery of performance charts

### 🖼️ Image Gallery
- Click "View Charts" to see all visualization plots
- Images are displayed in a full-screen overlay
- Press ESC or click "Close" to return to dashboard

## How to Use

### Option 1: Automatic (After Benchmarking)
When you run benchmarks, the dashboard automatically:
1. Generates with latest reports
2. Opens in your default browser

```bash
python main.py
# Dashboard opens automatically!
```

### Option 2: Manual (View Anytime)
Generate and view the dashboard anytime:

```bash
python view_dashboard.py
```

This will:
- Scan the `results/` folder
- Find all reports and charts
- Generate updated dashboard
- Open in your browser

### Option 3: Direct Access
Simply open the dashboard file directly:

```
results/dashboard.html
```

Double-click or drag to your browser!

## Dashboard Features in Detail

### 📊 Statistics Bar
At the top, see quick stats:
- **Total Reports**: Number of benchmark sessions
- **Total Benchmarks**: Sum of all individual benchmarks
- **Unique Models**: Different models you've tested
- **Charts Generated**: Number of visualization plots

### 🗂️ Report Cards
Each card is interactive:

**Hover Effect**: Card lifts up when you hover
**Color Coding**: Purple gradient for main actions, pink for images
**Organized Info**: Clear sections for stats, models, and actions

### 🖼️ Chart Gallery
When viewing charts:
- **Full Screen**: Dark overlay focuses on images
- **Grid Layout**: Automatically arranges charts
- **High Resolution**: Charts maintain full quality
- **Easy Navigation**: ESC key or button to close

## Tips & Tricks

### 🔄 Refresh for Latest
The dashboard is static HTML. To see new reports:
1. Run `python view_dashboard.py` again, OR
2. Refresh browser (F5) after benchmarking

### 📱 Mobile Friendly
The dashboard is responsive and works on:
- Desktop computers
- Tablets
- Mobile phones (though charts are better on larger screens)

### 🎨 Beautiful Design
- **Gradient backgrounds**: Modern purple gradient
- **Card-based layout**: Clean and organized
- **Smooth animations**: Hover effects and transitions
- **Professional typography**: Easy to read

### 🚀 Performance
- Lightweight HTML/CSS/JavaScript
- No external dependencies
- Loads instantly
- Works offline

## File Locations

```
results/
├── dashboard.html                          # Main dashboard (OPEN THIS!)
├── benchmark_report_TIMESTAMP.html         # Individual reports
├── benchmark_results_TIMESTAMP.json        # Raw data
├── benchmark_results_TIMESTAMP.csv         # Spreadsheet data
├── latency_comparison_TIMESTAMP.png        # Charts
├── throughput_comparison_TIMESTAMP.png
├── memory_usage_TIMESTAMP.png
└── energy_efficiency_TIMESTAMP.png
```

## Workflow Examples

### Daily Benchmarking
```bash
# Morning: Run benchmarks
python main.py
# Dashboard opens automatically with today's results

# Afternoon: Check progress
python view_dashboard.py
# See all reports including this morning's
```

### Model Comparison
```bash
# Run benchmark for Model A
python main.py --config model_a_config.yaml

# Run benchmark for Model B  
python main.py --config model_b_config.yaml

# View dashboard to compare
python view_dashboard.py
# All reports side-by-side!
```

### Historical Analysis
```bash
# View all past benchmarks
python view_dashboard.py

# Click through report cards
# Compare metrics over time
# Download specific JSONs for deeper analysis
```

## Customization

### Dashboard Auto-Generation
The dashboard is automatically generated:
- After every benchmark run
- When you run `view_dashboard.py`
- Uses all files in `results/` folder

### What Gets Displayed
- All JSON reports found
- Corresponding HTML reports
- All PNG chart files
- Organized by timestamp (newest first)

## Troubleshooting

### Dashboard is Empty
**Solution**: Run a benchmark first!
```bash
python main.py --quick
```

### Charts Don't Show
**Cause**: Charts might not be generated
**Solution**: Enable plots in config.yaml:
```yaml
output:
  plot_graphs: true
```

### Browser Doesn't Open
**Manual Open**: 
1. Navigate to results folder
2. Double-click `dashboard.html`

### Old Reports Not Showing
**Solution**: Regenerate dashboard:
```bash
python view_dashboard.py
```

## Keyboard Shortcuts

When viewing chart gallery:
- **ESC**: Close gallery and return to dashboard
- **F5**: Refresh dashboard with latest data
- **Ctrl+W**: Close browser tab

## Best Practices

1. **Keep Results Folder Organized**: Don't delete dashboard.html
2. **Regular Regeneration**: Run `view_dashboard.py` after multiple benchmarks
3. **Bookmark It**: Add dashboard.html to browser bookmarks
4. **Share Reports**: Share the entire results/ folder with team

## What's Next?

After viewing the dashboard:
1. Click report cards to see detailed metrics
2. Download JSONs for custom analysis
3. View charts for visual insights
4. Compare different configurations
5. Share insights with your team!

## Summary

The Interactive Dashboard makes it easy to:
- ✅ View all reports in one place
- ✅ Compare benchmarks visually
- ✅ Access detailed reports quickly
- ✅ Download data for analysis
- ✅ Share results with team

**Just run your benchmarks and the dashboard does the rest!** 🎉
