def run_analysis():
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    import os

    # Step 2: Ensure visuals folder exists
    os.makedirs('visuals', exist_ok=True)

    # Step 3: Load the dataset
    df = pd.read_csv('data/USvideos.csv')
    print("First 5 rows:")
    print(df.head())

    # Step 4: Basic info
    print("\nShape:", df.shape)
    print("\nColumns:", df.columns.tolist())
    print("\nMissing values:\n", df.isnull().sum())

    # Step 5: Clean data
    df.dropna(inplace=True)
    df['publish_time'] = pd.to_datetime(df['publish_time'])
    df['trending_date'] = pd.to_datetime(df['trending_date'], format='%y.%d.%m')

    # Step 6: Top trending categories
    top_categories = df['category_id'].value_counts().head(10)
    top_df = top_categories.reset_index()
    top_df.columns = ['category_id', 'count']

    plt.figure(figsize=(10,6))
    sns.barplot(data=top_df, x='category_id', y='count', hue='category_id', palette='viridis', legend=False)
    plt.title('Top Trending Categories')
    plt.xlabel('Category ID')
    plt.ylabel('Number of Videos')
    plt.tight_layout()
    plt.savefig('visuals/trending_categories.png')
    plt.close()

    # Step 7: Views vs Likes
    plt.figure(figsize=(10,6))
    sns.scatterplot(x='views', y='likes', data=df, alpha=0.5)
    plt.title('Views vs Likes')
    plt.xlabel('Views')
    plt.ylabel('Likes')
    plt.tight_layout()
    plt.savefig('visuals/views_vs_likes.png')
    plt.close()

    # Step 8: Most common tags
    all_tags = ','.join(df['tags'].astype(str)).split('|')
    tag_series = pd.Series(all_tags).value_counts().head(10)
    tag_df = tag_series.reset_index()
    tag_df.columns = ['tag', 'count']

    plt.figure(figsize=(10,6))
    sns.barplot(data=tag_df, x='count', y='tag', hue='tag', palette='magma', legend=False)
    plt.title('Most Common Tags')
    plt.xlabel('Frequency')
    plt.ylabel('Tags')
    plt.tight_layout()
    plt.savefig('visuals/common_tags.png')
    plt.close()
