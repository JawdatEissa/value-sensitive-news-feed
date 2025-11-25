# 📊 Report Figures

Publication-quality figures generated for the CMPT419 Final Report.

## Figure Index

| Figure | Filename | Key Insight |
|--------|----------|-------------|
| **Fig 1** | `fig1_bart_bias.png` | BART scores Urgent at 81% avg, Optimistic at only 14% |
| **Fig 2** | `fig2_correlation_heatmap.png` | Urgent+Controversial correlate at r=0.68 |
| **Fig 3** | `fig3_persona_distribution.png` | 61% Crisis Reporter, only 3% Solutions Journalist |
| **Fig 4** | `fig4_ranking_volatility.png` | Articles swing up to 28 positions by user preferences |
| **Fig 5** | `fig5_engagement_vs_values.png` | 80% different content than engagement feeds |
| **Fig 6** | `fig6_diversity_analysis.png` | Balanced config improves diversity by 60% |
| **Fig 7** | `fig7_config_performance.png` | Match scores vary from 14% to 81% by config |

## How to Use in Report

### LaTeX
```latex
\begin{figure}[h]
    \centering
    \includegraphics[width=0.8\textwidth]{figures/fig1_bart_bias.png}
    \caption{BART model scoring bias across value dimensions}
    \label{fig:bart-bias}
\end{figure}
```

### Markdown
```markdown
![BART Model Bias](figures/fig1_bart_bias.png)
*Figure 1: BART model scoring bias across value dimensions*
```

## Recommended Figure Placement

### Results Section
- **Fig 1**: BART Bias (shows raw model behavior)
- **Fig 2**: Correlation Heatmap (shows dimension relationships)
- **Fig 3**: Persona Distribution (shows content imbalance)
- **Fig 4**: Ranking Volatility (shows algorithm effectiveness)

### Discussion Section
- **Fig 5**: Engagement vs Values (main argument visualization)
- **Fig 6**: Diversity Analysis (filter bubble evidence)
- **Fig 7**: Configuration Performance (user control demonstration)

## Regenerating Figures

If you need to regenerate or modify figures:

```bash
cd value-news-feed
python scripts/generate_figures.py
```

Figures are saved at 300 DPI PNG format.

---

*Generated: November 2024*

