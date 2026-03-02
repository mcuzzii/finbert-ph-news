
import matplotlib.pyplot as plt
import numpy as np

# Data
models = ['Baseline (FPB)', 'Iterative Self-Train\n(Pipeline 2)', 'Static Augment\n(Pipeline 1)']
accuracy = [0.858, 0.859, 0.872]
f1_scores = [0.85, 0.86, 0.87]

x = np.arange(len(models))  # the label locations
width = 0.35  # the width of the bars

fig, ax = plt.subplots(figsize=(10, 6))
rects1 = ax.bar(x - width/2, accuracy, width, label='Accuracy', color='#A9CCE3')
rects2 = ax.bar(x + width/2, f1_scores, width, label='F1 Score', color='#2E86C1')

# Add some text for labels, title and custom x-axis tick labels, etc.
ax.set_ylabel('Score')
ax.set_title('Performance Comparison of Semi-Supervised Pipelines')
ax.set_xticks(x)
ax.set_xticklabels(models)
ax.set_ylim(0.80, 0.90)  # Zoom in to show differences
ax.legend(loc='upper left')

# Add value labels
def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height:.3f}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10, fontweight='bold')

autolabel(rects1)
autolabel(rects2)

fig.tight_layout()

# Save
plt.savefig('model_comparison.png', dpi=300)
print("Plot saved to model_comparison.png")
