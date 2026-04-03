import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pvo = pd.DataFrame({
    'L_mm': [10, 20, 30, 40, 50],
    'Ueff_V': [3.1, 7.3, 22.0, 30.0, 38.0]
})
pvo['S_mmV'] = 0.354 * pvo['L_mm'] / pvo['Ueff_V']

print(pvo)
print(f"\nСредняя чувствительность ПВО: {pvo['S_mmV'].mean():.2f} мм/В")
print(f"Стандартное отклонение: {pvo['S_mmV'].std():.2f} мм/В")

pgo = pd.DataFrame({
    'L_mm': [10, 20, 30, 40, 50],
    'Ueff_V': [4.2, 8.9, 24.0, 39.0, 42.0]
})
pgo['S_mmV'] = 0.354 * pgo['L_mm'] / pgo['Ueff_V']

print(f"\n{pgo}")
print(f"\nСредняя чувствительность ПГО: {pgo['S_mmV'].mean():.2f} мм/В")
print(f"Стандартное отклонение: {pgo['S_mmV'].std():.2f} мм/В")

max_sens = pd.DataFrame({
    'L_mm': [10, 20, 30, 40, 50],
    'Ueff_V': [0.0029, 0.0074, 0.0250, 0.0400, 0.0460]
})
max_sens['S_mmV'] = 0.354 * max_sens['L_mm'] / max_sens['Ueff_V']

print(f"\n{max_sens}")
print(f"\nСредняя максимальная чувствительность: {max_sens['S_mmV'].mean():.0f} мм/В")

K_m = max_sens['S_mmV'].mean() / pvo['S_mmV'].mean()
print(f"\nКоэффициент усиления: {K_m:.0f}")

lissajous = pd.DataFrame({
    'fx_fy_ratio': [1, 0.5, 3, 2],
    'fy_Hz': [50, 25, 150, 100]
})
lissajous['fx_Hz'] = lissajous['fx_fy_ratio'] * lissajous['fy_Hz']

print(f"\n{lissajous}")
print(f"\nСредняя частота: {lissajous['fx_Hz'].mean():.0f} Гц")

plt.figure(figsize=(8, 6))
plt.plot(pvo['Ueff_V'], pvo['S_mmV'], 'o-', color='blue', linewidth=2, markersize=8)
plt.xlabel('U_eff, B')
plt.ylabel('S_y, мм/B')
plt.title('Чувствительность пластин вертикального отклонения')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('sensitivity_vertical.png', dpi=150)
plt.close()

plt.figure(figsize=(8, 6))
plt.plot(pgo['Ueff_V'], pgo['S_mmV'], 's-', color='red', linewidth=2, markersize=8)
plt.xlabel('U_eff, B')
plt.ylabel('S_x, мм/B')
plt.title('Чувствительность пластин горизонтального отклонения')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('sensitivity_horizontal.png', dpi=150)
plt.close()

plt.figure(figsize=(8, 6))
plt.plot(max_sens['L_mm'], max_sens['S_mmV'], '^-', color='green', linewidth=2, markersize=8)
plt.xlabel('L, мм')
plt.ylabel('(S_y)_m, мм/B')
plt.title('Максимальная чувствительность осциллографа')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('max_sensitivity.png', dpi=150)
plt.close()

plt.figure(figsize=(8, 6))
plt.plot(lissajous['fy_Hz'], lissajous['fx_Hz'], 'D-', color='purple', linewidth=2, markersize=8)
plt.xlabel('f_y, Гц')
plt.ylabel('f_x, Гц')
plt.title('Зависимость измеряемой частоты от частоты генератора')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('lissajous_frequency.png', dpi=150)
plt.close()

print("\nГрафики сохранены:")
print("- sensitivity_vertical.png")
print("- sensitivity_horizontal.png")
print("- max_sensitivity.png")
print("- lissajous_frequency.png")