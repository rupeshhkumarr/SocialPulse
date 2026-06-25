import os
import google.generativeai as genai

def generate_insights(metrics: dict) -> dict:
    """
    Takes calculated metrics, formats a prompt, and uses the Gemini API 
    to generate an Executive Summary, Key Insights, and Recommendations.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        return {
            "Executive Summary": "No valid Gemini API key found. Please add it to your .env file.",
            "Key Insights": "Missing API Key.",
            "Recommendations": "Set up your API Key to get AI-powered recommendations."
        }

    genai.configure(api_key=api_key)
    
    # We will use gemini-2.5-flash as it's fast and suitable for this task
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
You are a social media analytics expert.

Analyze the following metrics:
Total Reach: {metrics.get('Total Reach')}
Total Engagement: {metrics.get('Total Engagement')}
Engagement Rate: {metrics.get('Engagement Rate')}%
Average Engagement Per Post: {metrics.get('Average Engagement Per Post')}
Top Performing Platform: {metrics.get('Top Platform')}
Growth Percentage: {metrics.get('Growth Percentage')}%

Provide exactly three sections in your response, labeled exactly as follows, with no extra intro/outro text. Make them professional and concise.

1. Executive Summary
(write a 2-3 sentence executive summary here)

2. Key Insights
(write 2-3 bullet points of key insights here)

3. Recommendations
(write 2-3 bullet points of actionable recommendations here)
"""

    try:
        response = model.generate_content(prompt)
        text = response.text
        
        # Parse the response text
        sections = {"Executive Summary": "", "Key Insights": "", "Recommendations": ""}
        
        # Simple parsing logic
        parts = text.split("2. Key Insights")
        if len(parts) > 1:
            sections["Executive Summary"] = parts[0].replace("1. Executive Summary", "").strip()
            sub_parts = parts[1].split("3. Recommendations")
            if len(sub_parts) > 1:
                sections["Key Insights"] = sub_parts[0].strip()
                sections["Recommendations"] = sub_parts[1].strip()
            else:
                sections["Key Insights"] = parts[1].strip()
        else:
            sections["Executive Summary"] = text.strip()
            
        return sections
        
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return {
            "Executive Summary": "Error generating insights due to API failure.",
            "Key Insights": str(e),
            "Recommendations": "Check API key and usage limits."
        }
