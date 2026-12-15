import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Approximate orbital elements (semi-major axis in AU, period in years)
# Simplified mean elements for clear visualization
planets = {
    'Mercury': {'a': 0.387, 'T': 0.241, 'color': '#A0522D', 'size': 30},
    'Venus':   {'a': 0.723, 'T': 0.615, 'color': '#DEB887', 'size': 50},
    'Earth':   {'a': 1.000, 'T': 1.000, 'color': '#4169E1', 'size': 55},
    'Mars':    {'a': 1.524, 'T': 1.881, 'color': '#FF4500', 'size': 40},
    'Jupiter': {'a': 5.203, 'T': 11.86, 'color': '#DAA520', 'size': 90},
    'Saturn':  {'a': 9.537, 'T': 29.46, 'color': '#F4A460', 'size': 75},
    'Uranus':  {'a': 19.19, 'T': 84.01, 'color': '#87CEEB', 'size': 60},
    'Neptune': {'a': 30.07, 'T': 164.8, 'color': '#1E90FF', 'size': 58},
}

def get_position(planet, years_from_now):
    """Simple Keplerian position (circular orbit approximation)"""
    a = planets[planet]['a']
    T = planets[planet]['T']
    theta = 2 * np.pi * (years_from_now / T)
    x = a * np.cos(theta)
    y = a * np.sin(theta)
    return x, y

# Create the figure
fig, ax = plt.subplots(figsize=(10, 10))
plt.subplots_adjust(bottom=0.25)

ax.set_aspect('equal')
ax.set_xlim(-35, 35)
ax.set_ylim(-35, 35)
ax.set_facecolor('black')
ax.set_title("Solar System \u2013 10,000 Year Slider", color='white', fontsize=14)
ax.tick_params(colors='white')
for spine in ax.spines.values():
    spine.set_color('white')

# Draw Sun
sun = ax.scatter([0], [0], c='yellow', s=180, zorder=5, label='Sun')

# Planet points and orbit trails
planet_points = {}
orbit_lines = {}

for name, data in planets.items():
    # Orbit circle
    theta = np.linspace(0, 2*np.pi, 400)
    x_orbit = data['a'] * np.cos(theta)
    y_orbit = data['a'] * np.sin(theta)
    line, = ax.plot(x_orbit, y_orbit, color=data['color'], alpha=0.3, linewidth=0.9)
    orbit_lines[name] = line
    
    # Planet marker
    point = ax.scatter([], [], c=data['color'], s=data['size'], zorder=4, label=name)
    planet_points[name] = point

ax.legend(loc='upper right', fontsize=8, facecolor='black', labelcolor='white')

# Time slider (-5000 to +5000 years)
ax_slider = plt.axes([0.2, 0.1, 0.6, 0.03], facecolor='#333333')
time_slider = Slider(
    ax_slider, 
    'Years from now', 
    -5000, 5000, 
    valinit=0, 
    valstep=10,
    color='#1E90FF'
)

def update(val):
    years = time_slider.val
    for name in planets:
        x, y = get_position(name, years)
        planet_points[name].set_offsets([[x, y]])
    ax.set_title(f"Solar System \u2013 Year offset: {years:+.0f} years", color='white', fontsize=14)
    fig.canvas.draw_idle()

time_slider.on_changed(update)

# Initial draw
update(0)
plt.show()
