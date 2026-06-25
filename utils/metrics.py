import pandas as pd

def calculate_kpis(df: pd.DataFrame) -> dict:
    """
    Calculates key performance indicators from the social media dataset.
    
    Expected DataFrame columns:
    Date, Platform, Impressions, Likes, Comments, Shares
    """
    if df.empty:
        return {}

    # Total Engagement = Likes + Comments + Shares
    df['Total Engagement'] = df['Likes'] + df['Comments'] + df['Shares']
    
    total_reach = int(df['Impressions'].sum())
    total_engagement = int(df['Total Engagement'].sum())
    
    # Engagement Rate = (Total Engagement / Total Reach) * 100
    engagement_rate = (total_engagement / total_reach * 100) if total_reach > 0 else 0.0
    
    # Average Engagement Per Post (Assuming each row is one day/post aggregation, but let's just average per row)
    avg_engagement_per_post = float(df['Total Engagement'].mean())
    
    # Top Performing Platform (by Engagement)
    platform_engagement = df.groupby('Platform')['Total Engagement'].sum()
    top_platform = platform_engagement.idxmax() if not platform_engagement.empty else "N/A"
    
    # Growth Percentage (Assuming we compare the first half of dates to the second half based on unique dates)
    # This is a simplified proxy for growth percentage since real logic requires prior period data.
    unique_dates = sorted(df['Date'].unique())
    if len(unique_dates) > 1:
        mid_point = len(unique_dates) // 2
        first_half = df[df['Date'].isin(unique_dates[:mid_point])]
        second_half = df[df['Date'].isin(unique_dates[mid_point:])]
        
        eng_first = first_half['Total Engagement'].sum()
        eng_second = second_half['Total Engagement'].sum()
        
        if eng_first > 0:
            growth_percentage = ((eng_second - eng_first) / eng_first) * 100
        else:
            growth_percentage = 100.0 if eng_second > 0 else 0.0
    else:
        growth_percentage = 0.0

    return {
        "Total Reach": total_reach,
        "Total Engagement": total_engagement,
        "Engagement Rate": round(engagement_rate, 2),
        "Average Engagement Per Post": round(avg_engagement_per_post, 2),
        "Top Platform": top_platform,
        "Growth Percentage": round(growth_percentage, 2)
    }
