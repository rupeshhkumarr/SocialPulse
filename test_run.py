import pandas as pd
from utils.metrics import calculate_kpis
from utils.visualizations import generate_all_charts
from utils.gemini_insights import generate_insights
from utils.report_generator import create_pdf_report
from dotenv import load_dotenv

load_dotenv()

print("Loading data...")
df = pd.read_csv("data/sample_social_data.csv")

print("Calculating metrics...")
metrics = calculate_kpis(df)
print(metrics)

print("Generating charts...")
chart_paths = generate_all_charts(df)
print(chart_paths)

print("Fetching insights...")
insights = generate_insights(metrics)
print("Insights:")
print(insights)

print("Creating PDF...")
pdf_bytes = create_pdf_report(metrics, chart_paths, insights)
print(f"PDF generated in memory successfully. Size: {len(pdf_bytes)} bytes")
print("Test completed successfully!")
