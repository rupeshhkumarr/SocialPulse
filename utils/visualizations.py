import matplotlib.pyplot as plt
import pandas as pd
import os

def create_reach_trend_chart(df: pd.DataFrame, save_path: str = "charts/reach_trend.png"):
    """Generates and saves a Reach Trend Chart."""
    daily_reach = df.groupby('Date')['Impressions'].sum()
    
    plt.figure(figsize=(8, 4))
    plt.plot(daily_reach.index, daily_reach.values, marker='o', color='#1f77b4', linestyle='-', linewidth=2)
    plt.title('Total Reach Trend', fontsize=14)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Impressions', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    return save_path

def create_engagement_trend_chart(df: pd.DataFrame, save_path: str = "charts/engagement_trend.png"):
    """Generates and saves an Engagement Trend Chart."""
    if 'Total Engagement' not in df.columns:
        df['Total Engagement'] = df['Likes'] + df['Comments'] + df['Shares']
        
    daily_engagement = df.groupby('Date')['Total Engagement'].sum()
    
    plt.figure(figsize=(8, 4))
    plt.plot(daily_engagement.index, daily_engagement.values, marker='s', color='#ff7f0e', linestyle='-', linewidth=2)
    plt.title('Total Engagement Trend', fontsize=14)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Engagement', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    return save_path

def create_platform_comparison_chart(df: pd.DataFrame, save_path: str = "charts/platform_comparison.png"):
    """Generates and saves a Platform Comparison Chart."""
    if 'Total Engagement' not in df.columns:
        df['Total Engagement'] = df['Likes'] + df['Comments'] + df['Shares']
        
    platform_data = df.groupby('Platform')[['Impressions', 'Total Engagement']].sum()
    
    fig, ax1 = plt.subplots(figsize=(8, 4))
    
    x = range(len(platform_data.index))
    width = 0.35
    
    ax1.bar([i - width/2 for i in x], platform_data['Impressions'], width, label='Impressions (Reach)', color='#1f77b4')
    ax1.set_ylabel('Impressions', color='#1f77b4', fontsize=12)
    ax1.tick_params(axis='y', labelcolor='#1f77b4')
    
    ax2 = ax1.twinx()
    ax2.bar([i + width/2 for i in x], platform_data['Total Engagement'], width, label='Engagement', color='#ff7f0e')
    ax2.set_ylabel('Total Engagement', color='#ff7f0e', fontsize=12)
    ax2.tick_params(axis='y', labelcolor='#ff7f0e')
    
    plt.title('Platform Comparison: Reach vs Engagement', fontsize=14)
    plt.xticks(x, platform_data.index)
    fig.tight_layout()
    plt.savefig(save_path)
    plt.close()
    return save_path

def generate_all_charts(df: pd.DataFrame) -> dict:
    """Generates all charts and returns their file paths."""
    os.makedirs('charts', exist_ok=True)
    paths = {
        "reach_trend": create_reach_trend_chart(df),
        "engagement_trend": create_engagement_trend_chart(df),
        "platform_comparison": create_platform_comparison_chart(df)
    }
    return paths
