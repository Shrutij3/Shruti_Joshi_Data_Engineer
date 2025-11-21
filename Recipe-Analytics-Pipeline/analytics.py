# analytics.py
import os
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

os.makedirs("output/charts", exist_ok=True)

def safe_read_csv(path, **kwargs):
    try:
        return pd.read_csv(path, **kwargs)
    except Exception:
        return pd.DataFrame()

recipes = safe_read_csv("output/recipe.csv")
ingredients = safe_read_csv("output/ingredients.csv")
interactions = safe_read_csv("output/interactions.csv")
steps_df = safe_read_csv("output/steps.csv")


if 'title' not in recipes.columns and 'name' in recipes.columns:
    recipes = recipes.rename(columns={'name': 'title'})


if 'recipe_title' in interactions.columns:
    interactions = interactions.rename(columns={'recipe_title': 'title_interaction'})

def save_chart(filename):
    plt.tight_layout()
    plt.savefig(filename)
    plt.clf()

lines = []

if not ingredients.empty and 'name' in ingredients.columns:
    top_ing = ingredients['name'].value_counts().head(10)
    lines.append("## Most common ingredients\n")
    for i, (name, cnt) in enumerate(top_ing.items(), 1):
        lines.append(f"{i}. {name} — {cnt}")
    ax = top_ing.plot(kind='bar', rot=45)
    ax.set_title("Top 10 Ingredients")
    ax.set_ylabel("Count")
    save_chart("output/charts/chart_01_top_ingredients.png")
else:
    lines.append("## Most common ingredients\nNo ingredient data available\n")


if not recipes.empty and 'prep_time' in recipes.columns:
    recipes['prep_time'] = pd.to_numeric(recipes['prep_time'], errors='coerce').fillna(0)
    prep_plot = recipes[['title','recipe_id','prep_time']].copy()
    if 'title' not in prep_plot.columns:
        prep_plot['title'] = prep_plot['recipe_id']
    prep_plot = prep_plot.sort_values('prep_time', ascending=False).head(30)
    lines.append(f"\n## Prep time (sample top 30)\n")
    for i, row in prep_plot.iterrows():
        lines.append(f"{row.get('title','')} — {row['prep_time']} min")
    ax = prep_plot.set_index('title')['prep_time'].plot(kind='bar')
    ax.set_title("Prep Time per Recipe (top 30 by prep time)")
    ax.set_ylabel("Prep time (minutes)")
    ax.set_xticklabels([t if len(t) < 25 else t[:22] + '...' for t in prep_plot['title']], rotation=45, ha='right')
    save_chart("output/charts/chart_02_prep_time_per_recipe.png")
else:
    lines.append("\n## Prep time (sample top 30)\nNo recipe/prep_time data available\n")


if not recipes.empty and 'difficulty' in recipes.columns:
    diff = recipes['difficulty'].fillna('unknown').value_counts()
    lines.append("\n## Difficulty distribution\n")
    for lvl, cnt in diff.items():
        lines.append(f"{lvl}: {cnt}")
    ax = diff.plot(kind='bar')
    ax.set_title("Difficulty Distribution")
    ax.set_ylabel("Count")
    save_chart("output/charts/chart_03_difficulty_distribution.png")
else:
    lines.append("\n## Difficulty distribution\nNo difficulty data available\n")


if not interactions.empty and 'type' in interactions.columns:
    likes = interactions[interactions['type']=='like']
    like_counts = likes.groupby('recipe_id').size().reset_index(name='like_count') if not likes.empty else pd.DataFrame(columns=['recipe_id','like_count'])
else:
    like_counts = pd.DataFrame(columns=['recipe_id','like_count'])

if not recipes.empty:
    merged = recipes.merge(like_counts, on='recipe_id', how='left')
    merged['like_count'] = merged['like_count'].fillna(0).astype(float)
    merged['prep_time'] = pd.to_numeric(merged['prep_time'], errors='coerce').fillna(0).astype(float)
    
    corr = 0.0
    if merged['prep_time'].std() > 0 and merged['like_count'].std() > 0:
        corr = merged['prep_time'].corr(merged['like_count'])
    lines.append(f"\n## Correlation prep_time vs likes: {corr:.3f}\n")

    x = merged['prep_time']
    y = merged['like_count']
    plt.scatter(x, y, alpha=0.7)

    if len(x.dropna()) > 1:
        m, b = np.polyfit(x, y, 1)
        xs = np.linspace(x.min(), x.max(), 100)
        plt.plot(xs, m*xs + b, color='orange', linewidth=2, label=f'fit: y={m:.2f}x+{b:.2f}')
        plt.legend()
    plt.xlabel("Prep time (min)")
    plt.ylabel("Like count")
    plt.title("Prep Time vs Likes (scatter + fit)")
    save_chart("output/charts/chart_04_prep_vs_likes_scatter.png")
else:
    lines.append("\n## Correlation prep_time vs likes\nInsufficient data\n")


if 'title_interaction' in interactions.columns:
    interactions['title'] = interactions['title_interaction']
elif not recipes.empty:
    interactions = interactions.merge(recipes[['recipe_id','title']], on='recipe_id', how='left')
else:
    interactions['title'] = interactions.get('recipe_id', '')

if 'title' not in interactions.columns:
    interactions['title'] = interactions.get('recipe_id','').astype(str)


if not interactions.empty and 'type' in interactions.columns:
    views = interactions[interactions['type']=='view']
    top_views = views['title'].value_counts().head(10)
    lines.append("\n## Top viewed recipes\n")
    for t, cnt in top_views.items():
        lines.append(f"{t} — {cnt}")
    if not top_views.empty:
        ax = top_views.plot(kind='bar')
        ax.set_title("Top Viewed Recipes (top 10)")
        ax.set_ylabel("Views")
        save_chart("output/charts/chart_05_top_viewed.png")
else:
    lines.append("\n## Top viewed recipes\nNo interactions/views data\n")


if not like_counts.empty and not ingredients.empty:
    q = like_counts['like_count'].quantile(0.75)
    high_recipes = like_counts[like_counts['like_count'] >= q]['recipe_id'].tolist()
    high_ings = ingredients[ingredients['recipe_id'].isin(high_recipes)]['name'].value_counts().head(10)
    lines.append("\n## Ingredients common in high-like recipes\n")
    if not high_ings.empty:
        for name, cnt in high_ings.items():
            lines.append(f"{name} — {cnt}")
        ax = high_ings.plot(kind='bar')
        ax.set_title("Top Ingredients in High-Like Recipes")
        ax.set_ylabel("Count")
        save_chart("output/charts/chart_06_high_like_ingredients.png")
    else:
        lines.append("None or insufficient data\n")
else:
    lines.append("\n## Ingredients common in high-like recipes\nNone or insufficient data\n")


if not steps_df.empty and 'recipe_id' in steps_df.columns:
    steps_count = steps_df.groupby('recipe_id').size().reset_index(name='step_count')
    if not recipes.empty:
        steps_count = steps_count.merge(recipes[['recipe_id','title']], on='recipe_id', how='left')
    steps_count = steps_count.sort_values('step_count', ascending=False).head(30)
    lines.append("\n## Steps per recipe (sample top 30)\n")
    for _, r in steps_count.iterrows():
        lines.append(f"{r.get('title', r['recipe_id'])} — {r['step_count']}")

    ax = steps_count.set_index(steps_count['title'].fillna(steps_count['recipe_id']))['step_count'].plot(kind='bar')
    ax.set_title("Steps per Recipe (top 30)")
    ax.set_ylabel("Number of steps")
    save_chart("output/charts/chart_07_steps_per_recipe.png")
else:
    lines.append("\n## Steps per recipe\nNo steps data available\n")


if not interactions.empty and 'user_id' in interactions.columns:
    top_users = interactions['user_id'].value_counts().head(10)
    lines.append("\n## Top users by interaction count\n")
    for uid, cnt in top_users.items():
        lines.append(f"{uid} — {cnt}")
    ax = top_users.plot(kind='bar')
    ax.set_title("Top Users by Interaction Count (top 10)")
    ax.set_ylabel("Interactions")
    save_chart("output/charts/chart_08_top_users.png")
else:
    lines.append("\n## Top users by interaction count\nNo interactions/user data\n")


if not interactions.empty and 'type' in interactions.columns:
    attempts = interactions[interactions['type']=='cook_attempt']
    top_attempts = attempts['title'].value_counts().head(10)
    lines.append("\n## Top cook_attempt recipes\n")
    for t, cnt in top_attempts.items():
        lines.append(f"{t} — {cnt}")
    if not top_attempts.empty:
        ax = top_attempts.plot(kind='bar')
        ax.set_title("Top Cook-Attempt Recipes (top 10)")
        ax.set_ylabel("Cook attempts")
        save_chart("output/charts/chart_09_top_attempts.png")
else:
    lines.append("\n## Top cook_attempt recipes\nNo cook_attempt data\n")


seed_id = "r_seed_veg_biryani"
seed_title = recipes[recipes['recipe_id']==seed_id]['title'].values[0] if (not recipes.empty and seed_id in recipes['recipe_id'].values) else seed_id

views_by_recipe = interactions[interactions['type']=='view'].groupby('recipe_id').size() if not interactions.empty else pd.Series(dtype=int)
likes_by_recipe = interactions[interactions['type']=='like'].groupby('recipe_id').size() if not interactions.empty else pd.Series(dtype=int)
attempts_by_recipe = interactions[interactions['type']=='cook_attempt'].groupby('recipe_id').size() if not interactions.empty else pd.Series(dtype=int)

seed_views = int(views_by_recipe.get(seed_id, 0))
seed_likes = int(likes_by_recipe.get(seed_id, 0))
seed_attempts = int(attempts_by_recipe.get(seed_id, 0))

lines.append(f"\n## Seed recipe engagement ({seed_title})\nviews: {seed_views}, likes: {seed_likes}, cook_attempts: {seed_attempts}\n")

plt.bar(["views","likes","attempts"], [seed_views, seed_likes, seed_attempts])
plt.title(f"Seed Recipe Engagement: {seed_title}")
save_chart("output/charts/chart_10_seed_engagement.png")

summary_path = Path("output/analytics_summary.md")
with summary_path.open("w", encoding="utf-8") as f:
    f.write("# Analytics Summary\n\n")
    for ln in lines:
        f.write(ln + "\n")
    f.write("\n")
    f.write("## Charts\n")
    f.write("All charts are saved to `output/charts/`:\n\n")
    for i in range(1, 11):
        f.write(f"- chart_{i:02d}_*.png\n")
    f.write("\n")
    f.write("## Notes\n")
    f.write("- Charts use simple bar / line / scatter formats for readability.\n")
    f.write("- If titles are missing, recipe IDs are shown instead.\n")

print("Analytics complete → output/analytics_summary.md and 10 charts in output/charts/")
