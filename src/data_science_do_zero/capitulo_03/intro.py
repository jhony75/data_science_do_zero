# Exemplo de uso da biblioteca Matplotlib para criar um gráfico simples.

import matplotlib.pyplot as plt

# Dados de exemplo representando o PIB mundial ao longo dos anos.
years = [1950, 1960, 1970, 1980, 1990, 2000, 2010]
gdp = [300.2, 543.3, 1075.9, 2862.5, 5979.6, 10289.7, 14958.3]

# Cria um gráfico de linha, anos no eixo x e PIB no eixo y
plt.plot(years, gdp, color='green', marker='o', linestyle='solid')

# Adiciona um título e rótulos aos eixos
plt.title("Nominal GDP")
plt.xlabel("Ano")
plt.ylabel("Bilhões de dólares")
plt.show()