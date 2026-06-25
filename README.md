# SocialPulse – AI-Powered Social Media Reporting Automation

SocialPulse is an MVP Streamlit application that automates the generation of social media performance reports. By uploading a standard CSV containing social media metrics, the application calculates KPIs, visualizes trends, and leverages Google's Gemini AI to automatically generate executive summaries, key insights, and actionable recommendations.

## Features
- **Automated KPI Calculations**: Total Reach, Total Engagement, Engagement Rate, Top Performing Platform, Growth Percentage.
- **Dynamic Visualizations**: Reach and Engagement trends, and Platform comparisons.
- **AI-Powered Insights**: Seamlessly integrates with Gemini API to automatically generate textual insights based on the calculated metrics.
- **Professional PDF Export**: Downloads a beautifully formatted, executive-ready PDF report containing all the charts and insights.

## Project Structure
```
SocialPulse/
├── app.py                     # Main Streamlit application
├── requirements.txt           # Python dependencies
├── .env.example               # Template for environment variables
├── data/
│   └── sample_social_data.csv # Sample dataset for testing
├── reports/                   # Directory where generated PDFs are stored
├── charts/                    # Directory for temporary chart image files
└── utils/
    ├── metrics.py             # Functions for calculating KPIs
    ├── visualizations.py      # Matplotlib functions for charting
    ├── gemini_insights.py     # Gemini API integration and prompt generation
    └── report_generator.py    # ReportLab logic for PDF generation
```

## Setup Instructions

1. **Install Python**: Ensure you have Python 3.9+ installed.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Environment Variables**:
   - Copy `.env.example` to `.env`.
   - Add your Gemini API key:
     ```env
     GEMINI_API_KEY=your_actual_key_here
     ```
4. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

## Usage
1. Open the Streamlit dashboard in your browser.
2. Use the sidebar to upload a CSV file (you can use `data/sample_social_data.csv`).
3. Click **Generate Report**. The system will process the data, calculate KPIs, generate charts, fetch insights from Gemini, and build a PDF.
4. Review the dashboard and click **Download Report** to get the generated PDF.
