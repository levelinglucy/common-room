import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def render(ax, s, tf, xyr, title='', color_time=True):
    x,y,rad = xyr; fr = s>=1
    c = tf[fr] if color_time else 'w'
    ax.set_facecolor('#0b1020')
    ax.scatter(x[fr], y[fr], c=c, cmap='Blues_r' if color_time else None, s=(300/ (rad[fr].max()+5))**2*0.9, marker='h', linewidths=0)
    m = rad[fr].max()*1.05; ax.set_xlim(-m,m); ax.set_ylim(-m,m); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title, fontsize=8, color='k')
