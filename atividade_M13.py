# Projeto Módulo 13

# Importando biblioteca
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import plotly.express as px # biblioteca para gráficos interativos

# Importando o arquivo
df = pd.read_csv("MODULO7_PROJETOFINAL.csv", sep=',')
df.head(10)
print(df.columns.tolist())

# Traduzindo os nomes das categorias para facilitar a visualização
traducao = {
    'lacteos': 'Laticinios',
    'belleza-y-cuidado-personal': 'Beleza e Cuidados Pessoais',
    'congelados': 'Congelados',
    'comidas-preparadas': 'Comidas Preparadas',
    'frutas': 'Frutas',
    'instantaneos-y-sopas': 'Instantaneos e Sopas',
    'verduras': 'Verduras'
}

df['Categoria_PT'] = df['Categoria'].replace(traducao)

# 1. Calculando a média e mediana de 'preço_normal' por categoria de produto.
# Média:
print("Média dos preços por categoria: ", df.groupby('Categoria_PT')['Preco_Normal'].mean().reset_index().sort_values(by = 'Preco_Normal', ascending = False))

# Mediana:
print("Mediana dos preços por categoria: ", df.groupby('Categoria_PT')['Preco_Normal'].median().reset_index().sort_values(by = 'Preco_Normal', ascending = False))

# A maioria das categorias apresenta valores de média e mediana bastante diferentes, o que indica a presença de outliers ou uma distribuição não normal dos preços.
# Na categoria "Comidas Preparadas", a mediana é maior que a média, enquanto nas demais categorias a mediana permanece abaixo da média.

# 2. Calculando o desvio padrão por categoria de produto
desvio_padrao_por_categoria = df.groupby('Categoria_PT')['Preco_Normal'].std().reset_index()
print("Desvio padrão por categoria: ", desvio_padrao_por_categoria)

# Observa-se que o desvio padrão é alto em todas as categorias. As maiores variações ocorrem em Laticínios, Beleza e Cuidados Pessoais, Congelados e Comidas Preparadas.
# Já as menores variações são encontradas em Instantâneos e Sopas, Frutas e Verduras.

# Laticínios: há uma grande diferença entre média e mediana, com a média bem acima da mediana. Isso sugere a presença de valores muito altos que puxam a média para cima (outliers).
# Beleza e Cuidados Pessoais: também apresenta diferença entre média e mediana, embora menos acentuada. Ainda assim, a média maior indica outliers influenciando os valores.
# Congelados: a média está consideravelmente acima da mediana, reforçando a existência de preços extremos.
# Comidas Preparadas: a média supera bastante a mediana, indicando forte presença de outliers ou grande variabilidade nos preços dentro da categoria.

# 3. Plotando um boxplot com os valores de Preço Normal com as categorias Laticíneos, Beleza e Cuidados Pessoais, Congelados e Comidas preparadas
categorias_sd_alto = ['Laticinios', 'Beleza e Cuidados Pessoais', 'Congelados', 'Comidas Preparadas']
df_filtro = df[df['Categoria_PT'].isin(categorias_sd_alto)]
plt.figure(figsize=(14, 8))
df_filtro.boxplot(column = 'Preco_Normal', by = 'Categoria_PT')
plt.title('Categorias com Alto Desvio Padrão')
plt.suptitle('')
plt.xlabel('Categorias', fontsize=12)
plt.ylabel('Preço Normal', fontsize=12)
# Formatando o eixo Y
formatter = ticker.FuncFormatter(lambda x, pos: f'{x/1000:.1f}K')
plt.gca().yaxis.set_major_formatter(formatter)
plt.grid(False)
plt.xticks(rotation = 0)
plt.show()

# 4. Gráfico de barras com a média de descontos por categoria
desconto_categoria = df.groupby('Categoria_PT')['Desconto'].mean().reset_index().sort_values(by='Desconto', ascending=False)
plt.figure(figsize= (12, 8))
plt.barh(desconto_categoria['Categoria_PT'], desconto_categoria['Desconto'])
plt.title('Média de Descontos por Categoria', fontsize=12)
plt.xlabel('Categorias', fontsize=12)
plt.ylabel('Desconto Médio', fontsize=12)
plt.xticks(rotation= 0)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# 5. Plotando um gráfico de mapa interativo agrupando os dados por categoria, marca e trazendo a média de desconto
categoria_marca = df.groupby(['Categoria_PT', 'Marca'])['Desconto'].mean().reset_index()
fig = px.treemap(categoria_marca,
                 path = ['Categoria_PT', 'Marca'],
                 values = 'Desconto',
                 title = 'Desconto médio por Marca e Categorias',
                 color = 'Categoria_PT')
fig.show()