import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# Create figure
fig, ax = plt.subplots(1, 1, figsize=(14, 10))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.axis('off')

# Title
ax.text(5, 11.5, 'Organization Management Service - Architecture', 
        fontsize=18, fontweight='bold', ha='center')

# Colors
client_color = '#E3F2FD'
fastapi_color = '#C8E6C9'
mongo_color = '#FFF9C4'
arrow_color = '#424242'

# Layer 1: Client Layer
client_box = FancyBboxPatch((1, 9.5), 8, 1.2, boxstyle='round,pad=0.1', 
                            facecolor=client_color, edgecolor='black', linewidth=2)
ax.add_patch(client_box)
ax.text(5, 10.3, 'Client Layer', fontsize=14, fontweight='bold', ha='center')
ax.text(2.5, 9.8, '• Web Browser', fontsize=10, ha='left')
ax.text(5, 9.8, '• Swagger UI', fontsize=10, ha='left')
ax.text(7.5, 9.8, '• API Clients', fontsize=10, ha='left')

# Arrow 1
arrow1 = FancyArrowPatch((5, 9.5), (5, 8.8), arrowstyle='->', 
                        mutation_scale=30, linewidth=2, color=arrow_color)
ax.add_patch(arrow1)
ax.text(5.5, 9.1, 'HTTP/HTTPS', fontsize=9, style='italic')

# Layer 2: FastAPI Application
fastapi_box = FancyBboxPatch((1, 4.5), 8, 4, boxstyle='round,pad=0.1',
                             facecolor=fastapi_color, edgecolor='black', linewidth=2)
ax.add_patch(fastapi_box)
ax.text(5, 8.2, 'FastAPI Application Server', fontsize=14, fontweight='bold', ha='center')

# FastAPI sub-components
components = [
    (7.8, 'API Routes'),
    (7.3, 'Routes: /org/create, /org/get, /org/update, /org/delete'),
    (6.8, 'Auth: /admin/login'),
    (6.2, 'Service Layer (Business Logic)'),
    (5.7, 'OrganizationService, AuthService'),
    (5.1, 'Repository Layer (Data Access)'),
    (4.6, 'OrganizationRepository'),
]

for y, text in components:
    if 'Routes' in text or 'Service' in text or 'Repository' in text:
        ax.text(1.5, y, text, fontsize=11, fontweight='bold')
    else:
        ax.text(2, y, text, fontsize=9, style='italic', color='#424242')

# Core utilities box
core_box = FancyBboxPatch((6.5, 4.7), 2.3, 1, boxstyle='round,pad=0.05',
                          facecolor='#FFECB3', edgecolor='#FF6F00', linewidth=1.5)
ax.add_patch(core_box)
ax.text(7.65, 5.4, 'Core Utilities', fontsize=10, fontweight='bold', ha='center')
ax.text(7.65, 5.1, '• Security (JWT)', fontsize=8, ha='center')
ax.text(7.65, 4.9, '• Database Manager', fontsize=8, ha='center')

# Arrow 2
arrow2 = FancyArrowPatch((5, 4.5), (5, 3.8), arrowstyle='->', 
                        mutation_scale=30, linewidth=2, color=arrow_color)
ax.add_patch(arrow2)
ax.text(5.5, 4.1, 'Motor Driver', fontsize=9, style='italic')

# Layer 3: MongoDB
mongo_box = FancyBboxPatch((1, 0.3), 8, 3.2, boxstyle='round,pad=0.1',
                           facecolor=mongo_color, edgecolor='black', linewidth=2)
ax.add_patch(mongo_box)
ax.text(5, 3.2, 'MongoDB Database', fontsize=14, fontweight='bold', ha='center')

# Master Database
master_box = FancyBboxPatch((1.5, 1.5), 3, 1.3, boxstyle='round,pad=0.05',
                            facecolor='#FFE082', edgecolor='#F57C00', linewidth=2)
ax.add_patch(master_box)
ax.text(3, 2.5, 'Master Database', fontsize=11, fontweight='bold', ha='center')
ax.text(3, 2.15, 'organizations collection:', fontsize=9, ha='center')
ax.text(3, 1.9, '• org metadata', fontsize=8, ha='center')
ax.text(3, 1.7, '• admin credentials', fontsize=8, ha='center')

# Dynamic Collections
ax.text(6.8, 2.65, 'Dynamic Collections', fontsize=11, fontweight='bold', ha='center')
ax.text(6.8, 2.4, '(One per Organization)', fontsize=8, ha='center', style='italic')

dynamic_collections = [
    (5.5, 2, 'org_techcorp'),
    (6.8, 2, 'org_cybersecurity'),
    (8.1, 2, 'org_startup'),
]

for x, y, name in dynamic_collections:
    coll_box = FancyBboxPatch((x-0.6, y-0.25), 1.2, 0.4, boxstyle='round,pad=0.02',
                             facecolor='#A5D6A7', edgecolor='#2E7D32', linewidth=1.5)
    ax.add_patch(coll_box)
    ax.text(x, y, name, fontsize=8, ha='center', va='center')

ax.text(6.8, 1.3, '...', fontsize=16, ha='center', fontweight='bold')

# Legend box on the right
legend_box = FancyBboxPatch((0.2, 0.5), 0.8, 2, boxstyle='round,pad=0.05',
                            facecolor='white', edgecolor='black', linewidth=1)
ax.add_patch(legend_box)
ax.text(0.6, 2.3, 'Key:', fontsize=10, fontweight='bold', ha='center')
ax.text(0.6, 2.05, '→ Async', fontsize=8, ha='center')
ax.text(0.6, 1.85, '→ JWT Auth', fontsize=8, ha='center')
ax.text(0.6, 1.65, '→ Argon2', fontsize=8, ha='center')
ax.text(0.6, 1.45, '→ REST API', fontsize=8, ha='center')

# Footer
ax.text(5, 0.1, 'Multi-Tenant Architecture with Collection-per-Tenant Pattern', 
        fontsize=10, ha='center', style='italic', color='#616161')

plt.tight_layout()
plt.savefig('architecture-diagram.png', dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
print('✅ Architecture diagram saved as architecture-diagram.png')
plt.close()
