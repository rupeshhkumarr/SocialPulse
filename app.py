import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv

# Import utility functions
from utils.metrics import calculate_kpis
from utils.visualizations import generate_all_charts
from utils.gemini_insights import generate_insights
from utils.report_generator import create_pdf_report

# Load environment variables
load_dotenv()

st.set_page_config(page_title="SocialPulse Analytics", layout="wide", page_icon="📈")

def main():
    st.title("📈 SocialPulse – AI-Powered Social Media Reporting")
    st.markdown("Automate your social media reporting. Upload your metrics CSV, and let AI generate insights and a professional PDF report.")

    # Sidebar for File Upload
    with st.sidebar:
        st.header("1. Upload Data")
        uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])
        
        st.markdown("---")
        st.markdown("### CSV Column Requirements:")
        st.markdown("- `Date`\n- `Platform`\n- `Impressions`\n- `Likes`\n- `Comments`\n- `Shares`")
        
        if st.button("Use Sample Data"):
            if os.path.exists("data/sample_social_data.csv"):
                uploaded_file = "data/sample_social_data.csv"
                st.success("Sample data loaded!")
            else:
                st.error("Sample data not found.")

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("Data successfully loaded!")
            
            with st.expander("Preview Data"):
                st.dataframe(df.head())
                
            if st.button("Generate Report", type="primary"):
                with st.spinner("Analyzing data and generating report..."):
                    # 1. Calculate KPIs
                    metrics = calculate_kpis(df)
                    
                    # 2. Generate Charts
                    chart_paths = generate_all_charts(df)
                    
                    # 3. Generate AI Insights
                    insights = generate_insights(metrics)
                    
                    # 4. Create PDF Report
                    pdf_bytes = create_pdf_report(metrics, chart_paths, insights)
                    
                st.success("Report Generated Successfully!")
                
                st.markdown("---")
                
                # Render Dashboard
                st.header("📊 Dashboard")
                
                # KPI Cards
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Total Reach", f"{metrics['Total Reach']:,}", f"{metrics['Growth Percentage']}%")
                col2.metric("Total Engagement", f"{metrics['Total Engagement']:,}")
                col3.metric("Engagement Rate", f"{metrics['Engagement Rate']}%")
                col4.metric("Top Platform", metrics['Top Platform'])
                
                st.markdown("---")
                
                # Charts
                st.header("📈 Trends")
                col_c1, col_c2 = st.columns(2)
                with col_c1:
                    st.image(chart_paths["reach_trend"], use_column_width=True)
                with col_c2:
                    st.image(chart_paths["engagement_trend"], use_column_width=True)
                    
                st.image(chart_paths["platform_comparison"], use_column_width=True)
                
                st.markdown("---")
                
                # AI Insights
                st.header("🧠 AI Insights")
                st.subheader("Executive Summary")
                st.write(insights.get("Executive Summary", ""))
                
                col_i1, col_i2 = st.columns(2)
                with col_i1:
                    st.subheader("Key Insights")
                    st.write(insights.get("Key Insights", "").replace('*', '•'))
                with col_i2:
                    st.subheader("Recommendations")
                    st.write(insights.get("Recommendations", "").replace('*', '•'))
                    
                st.markdown("---")
                
                # Download Button
                st.header("📥 Download Final Report")
                st.download_button(
                    label="Download PDF Report",
                    data=pdf_bytes,
                    file_name="SocialPulse_Report.pdf",
                    mime="application/pdf",
                    type="primary"
                )
        except Exception as e:
            st.error(f"An error occurred: {e}")
    else:
        st.info("Please upload a CSV file or click 'Use Sample Data' in the sidebar to begin.")

if __name__ == "__main__":
    main()
