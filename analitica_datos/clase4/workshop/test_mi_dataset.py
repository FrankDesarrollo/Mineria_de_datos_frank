import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

# Configurar para que se abra en el navegador
pio.renderers.default = "browser"

print("=" * 70)
print("🎨 GENERANDO VISUALIZACIONES INTERACTIVAS")
print("=" * 70)

# ========================================
# CARGAR DATOS
# ========================================
print("\n🔄 Cargando datos...")

df = pd.read_csv('mi_dataset/Estadísticas_de_la_Población_en_el_proceso_de_reincorporación_20251014.csv', 
                 encoding='utf-8')

print(f"✅ {len(df):,} registros cargados\n")

# ========================================
# GRÁFICO 1: DISTRIBUCIÓN POR SEXO (PIE CHART)
# ========================================
print("📊 Gráfico 1: Distribución por Sexo (se abrirá en tu navegador)")

sexo_counts = df['Sexo'].value_counts().reset_index()
sexo_counts.columns = ['Sexo', 'Cantidad']

fig1 = px.pie(
    sexo_counts,
    values='Cantidad',
    names='Sexo',
    title='<b>Distribución por Sexo - Proceso de Reincorporación</b>',
    color_discrete_sequence=['#3498db', '#e74c3c', '#95a5a6'],
    hole=0.4  # Donut chart
)

fig1.update_traces(
    textposition='inside',
    textinfo='percent+label',
    hovertemplate='<b>%{label}</b><br>Cantidad: %{value:,}<br>Porcentaje: %{percent}<extra></extra>'
)

fig1.update_layout(
    template='plotly_white',
    height=600,
    font=dict(size=14)
)

fig1.show()

# ========================================
# GRÁFICO 2: TOP 15 DEPARTAMENTOS (BAR HORIZONTAL)
# ========================================
print("📊 Gráfico 2: Top 15 Departamentos")

top_deptos = df['Departamento de Residencia Descr'].value_counts().head(15).reset_index()
top_deptos.columns = ['Departamento', 'Cantidad']

fig2 = px.bar(
    top_deptos,
    x='Cantidad',
    y='Departamento',
    orientation='h',
    title='<b>Top 15 Departamentos con Mayor Población en Reincorporación</b>',
    color='Cantidad',
    color_continuous_scale='Viridis',
    text='Cantidad'
)

fig2.update_traces(
    texttemplate='%{text:,}',
    textposition='outside',
    hovertemplate='<b>%{y}</b><br>Población: %{x:,}<extra></extra>'
)

fig2.update_layout(
    template='plotly_white',
    height=700,
    yaxis={'categoryorder': 'total ascending'},
    showlegend=False,
    font=dict(size=12)
)

fig2.show()

# ========================================
# GRÁFICO 3: DISTRIBUCIÓN POR GRUPO ETARIO (BAR)
# ========================================
print("📊 Gráfico 3: Distribución por Grupo Etario")

edad_counts = df['GrupoEtario'].value_counts().sort_index().reset_index()
edad_counts.columns = ['Grupo Etario', 'Cantidad']

fig3 = px.bar(
    edad_counts,
    x='Grupo Etario',
    y='Cantidad',
    title='<b>Distribución por Grupo Etario</b>',
    color='Cantidad',
    color_continuous_scale='Blues',
    text='Cantidad'
)

fig3.update_traces(
    texttemplate='%{text:,}',
    textposition='outside',
    hovertemplate='<b>%{x}</b><br>Cantidad: %{y:,}<extra></extra>'
)

fig3.update_layout(
    template='plotly_white',
    height=600,
    showlegend=False,
    xaxis_tickangle=-45
)

fig3.show()

# ========================================
# GRÁFICO 4: NIVEL EDUCATIVO (TREEMAP)
# ========================================
print("📊 Gráfico 4: Nivel Educativo (Treemap)")

educacion = df['Nivel Educativo'].value_counts().reset_index()
educacion.columns = ['Nivel Educativo', 'Cantidad']

fig4 = px.treemap(
    educacion,
    path=['Nivel Educativo'],
    values='Cantidad',
    title='<b>Distribución por Nivel Educativo</b>',
    color='Cantidad',
    color_continuous_scale='RdYlGn'
)

fig4.update_traces(
    textinfo='label+value+percent parent',
    hovertemplate='<b>%{label}</b><br>Cantidad: %{value:,}<br>%{percentParent}<extra></extra>'
)

fig4.update_layout(
    template='plotly_white',
    height=600
)

fig4.show()

# ========================================
# GRÁFICO 5: DASHBOARD COMPARATIVO (4 GRÁFICOS EN UNO)
# ========================================
print("📊 Gráfico 5: Dashboard Comparativo")

fig5 = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        'Bancarización',
        'Proyectos Productivos Desembolsados',
        'Casos de Riesgo',
        'Población Étnica (Top 5)'
    ),
    specs=[[{'type': 'pie'}, {'type': 'pie'}],
           [{'type': 'pie'}, {'type': 'bar'}]]
)

# Subplot 1: Bancarización
banc = df['Bancarizado'].value_counts()
fig5.add_trace(
    go.Pie(
        labels=banc.index, 
        values=banc.values, 
        name='Bancarización',
        marker=dict(colors=['#2ecc71', '#e74c3c'])
    ),
    row=1, col=1
)

# Subplot 2: Proyectos Productivos
proj = df['Desembolso Proyecto Productivo de Reincorporación Económica-PRE '].value_counts()
fig5.add_trace(
    go.Pie(
        labels=proj.index, 
        values=proj.values, 
        name='Proyectos',
        marker=dict(colors=['#3498db', '#95a5a6'])
    ),
    row=1, col=2
)

# Subplot 3: Casos de Riesgo
riesgo = df['Ha presentado casos de riesgo'].value_counts()
fig5.add_trace(
    go.Pie(
        labels=riesgo.index, 
        values=riesgo.values, 
        name='Riesgo',
        marker=dict(colors=['#e67e22', '#34495e'])
    ),
    row=2, col=1
)

# Subplot 4: Étnico (Top 5)
etnico = df['Etnico'].value_counts().head(5)
fig5.add_trace(
    go.Bar(
        x=etnico.index, 
        y=etnico.values, 
        name='Étnico',
        marker=dict(color='#9b59b6')
    ),
    row=2, col=2
)

fig5.update_layout(
    title_text='<b>Dashboard Comparativo - Indicadores Clave</b>',
    template='plotly_white',
    height=900,
    showlegend=False,
    font=dict(size=12)
)

fig5.show()

# ========================================
# GRÁFICO 6: TOP 10 MUNICIPIOS (SUNBURST)
# ========================================
print("📊 Gráfico 6: Top 10 Municipios")

top_munic = df['Municipio de Residencia Descr'].value_counts().head(10).reset_index()
top_munic.columns = ['Municipio', 'Cantidad']

fig6 = px.bar(
    top_munic,
    x='Municipio',
    y='Cantidad',
    title='<b>Top 10 Municipios con Mayor Población en Reincorporación</b>',
    color='Cantidad',
    color_continuous_scale='Reds',
    text='Cantidad'
)

fig6.update_traces(
    texttemplate='%{text:,}',
    textposition='outside'
)

fig6.update_layout(
    template='plotly_white',
    height=600,
    showlegend=False,
    xaxis_tickangle=-45
)

fig6.show()

print("\n" + "=" * 70)
print("✅ ¡Todas las visualizaciones fueron generadas!")
print("   Se abrieron 6 pestañas en tu navegador con gráficos interactivos")
print("=" * 70)