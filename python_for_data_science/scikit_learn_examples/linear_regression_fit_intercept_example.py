import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Dados artificiais: preço da casa em função do tamanho
X = np.array([50, 100, 150, 200, 250]).reshape(-1, 1)  # tamanho
y = np.array([120, 220, 320, 420, 520])  # preço (em mil)

# Modelo com intercepto
model_with_b = LinearRegression(fit_intercept=True)
model_with_b.fit(X, y)

# Modelo sem intercepto
model_no_b = LinearRegression(fit_intercept=False)
model_no_b.fit(X, y)

# Previsões
x_line = np.linspace(0, 300, 100).reshape(-1, 1)
y_with_b = model_with_b.predict(x_line)
y_no_b = model_no_b.predict(x_line)

# Plot
plt.scatter(X, y, label="Dados reais")
plt.plot(x_line, y_with_b, label=f"Com intercepto (b={model_with_b.intercept_:.2f})")
plt.plot(x_line, y_no_b, label="Sem intercepto (forçado a passar na origem)")
plt.legend()
plt.show()

"""
Use fit_intercept=True na maioria dos casos (é o padrão).
Use fit_intercept=False só quando:
Seus dados já foram centralizados (média = 0) ou
Existe uma razão matemática/lógica para a reta passar pela origem.
"""