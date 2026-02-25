"""Generate a table of visually observed clusters from the t-SNE 2D plot."""
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['figure.dpi'] = 150
matplotlib.rcParams['font.family'] = 'DejaVu Sans'
plt.style.use('dark_background')

# ── Clusters identified visually from the t-SNE 2D plot ──
clusters = [
    {
        'region': 'Top-left',
        'words': 'samācaret, karma',
        'meanings': 'should practice/observe, action/ritual deed',
        'interpretation': 'Both relate to performing actions/rituals — the text prescribes what actions (karma) one should practice (samācaret)',
    },
    {
        'region': 'Top-center',
        'words': 'taṃ, śrāddhaṃ',
        'meanings': 'him/that (accusative), funeral rite/offering',
        'interpretation': 'Accusative pronoun paired with ritual noun — "that [rite]" is a common phrase in ritual instruction texts',
    },
    {
        'region': 'Top-right',
        'words': 'kṛtvā, yadi',
        'meanings': 'having done (past part.), if (conditional)',
        'interpretation': 'Conditional ritual rules — "if, having done [X]..." is a standard dharmaśāstra sentence pattern',
    },
    {
        'region': 'Center-left',
        'words': 'ca, vā, bhavet, tadā',
        'meanings': 'and, or, should become, then',
        'interpretation': 'Connectives + consequence verbs — "A and/or B should become [result], then..." forms the core legal formula',
    },
    {
        'region': 'Center',
        'words': 'na, eva, pi',
        'meanings': 'not, only/indeed, also/even',
        'interpretation': 'Emphasis & negation particles — these modify verbs/clauses and appear in similar grammatical positions',
    },
    {
        'region': 'Right',
        'words': 'tataḥ, ca, punaḥ, tathā',
        'meanings': 'thereafter, and, again/moreover, thus/so',
        'interpretation': 'Sequencing adverbs — all used to chain instructions: "and then... moreover... thus..."',
    },
    {
        'region': 'Bottom-left',
        'words': 'kevalam, param',
        'meanings': 'only/merely, supreme/highest',
        'interpretation': 'Degree/extent words — both qualify intensity: "only this" vs "the supreme [form of]"',
    },
    {
        'region': 'Bottom-right',
        'words': 'vai, te, tatra',
        'meanings': 'indeed/truly, they/to you, there/in that place',
        'interpretation': 'Demonstrative/locative cluster — pointing to people, places, and emphasis in prescriptive statements',
    },
    {
        'region': 'Far right',
        'words': 'sā, syāt',
        'meanings': 'she/that (fem.), would be (verb)',
        'interpretation': 'Feminine subject + verb — "she/that [woman] would be..." common in rules about women\'s dharma',
    },
]

# ── Render table ──
fig, ax = plt.subplots(figsize=(20, 11))
ax.axis('off')
ax.set_title('t-SNE 2D — Visual Word Clusters & Their Meanings (Sanskrit Corpus)',
             fontsize=16, fontweight='bold', pad=20, color='white')

col_labels = ['Region', 'Words (close together)', 'Meanings', 'Why they cluster']
table_rows = []
for cl in clusters:
    table_rows.append([cl['region'], cl['words'], cl['meanings'], cl['interpretation']])

table = ax.table(cellText=table_rows, colLabels=col_labels, loc='center', cellLoc='left')
table.auto_set_font_size(False)
table.set_fontsize(9)
table.scale(1, 2.5)

# Style header
for j in range(len(col_labels)):
    cell = table[0, j]
    cell.set_facecolor('#6c5ce7')
    cell.set_text_props(color='white', fontweight='bold', fontsize=10)

# Style body
colors = ['#e74c3c','#3498db','#2ecc71','#f39c12','#9b59b6','#1abc9c','#e67e22','#2980b9','#c0392b']
for i in range(1, len(table_rows) + 1):
    c = colors[(i-1) % len(colors)]
    r, g, b = int(c[1:3],16)/255, int(c[3:5],16)/255, int(c[5:7],16)/255
    for j in range(len(col_labels)):
        cell = table[i, j]
        cell.set_facecolor((r, g, b, 0.15))
        cell.set_text_props(color='#ddd')
        cell.set_edgecolor('#444')

# Column widths
col_widths = [0.08, 0.18, 0.26, 0.40]
for j, w in enumerate(col_widths):
    for i in range(len(table_rows) + 1):
        table[i, j].set_width(w)

plt.tight_layout()
plt.savefig('tsne_cluster_table.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
print('Saved: tsne_cluster_table.png')
