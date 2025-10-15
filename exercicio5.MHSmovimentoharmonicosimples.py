import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd # Usado para gráficos no Streamlit

# --- Configurações Iniciais ---
st.set_page_config(layout="wide")

# Título principal do aplicativo
st.title('Simulador Interativo de Fenômenos Físicos')

# --- Controles na Sidebar (Válido para a aplicação toda) ---
st.sidebar.header('Controles de Simulação')

# Controles para MHS
st.sidebar.subheader('Parâmetros de Onda (MHS)')
frequencia = st.sidebar.slider("Frequência (Hz)", 0.0, 10.0, 1.0, key='freq_mhs')
amplitude = st.sidebar.slider("Amplitude (A)", 0, 5, 2, key='ampl_mhs')
tempo_max = st.sidebar.slider("Tempo Máximo (s)", 1, 10, 5, key='tempo_mhs')

# --- Estrutura Principal com Abas ---
aba_mhs, aba_queda, aba_ohm, aba_newton, aba_dilatacao = st.tabs([
    "1. MHS (Onda)",
    "2. Queda Livre",
    "3. Lei de Ohm", 
    "4. 2ª Lei de Newton",
    "5. Dilatação Térmica"
])

# -----------------------------------------------------------
# ABA 1: MHS (Movimento Harmônico Simples)
# -----------------------------------------------------------
with aba_mhs:
    st.header('Movimento Harmônico Simples (MHS)')
    st.write("Equação: $$y(t) = A \cdot \sin(2\pi f t)$$")

    # 1. Cálculo da Onda
    t = np.linspace(0, tempo_max, 500)
    W = 2 * np.pi * frequencia
    y = amplitude * np.sin(W * t)

    # 2. Criação e Exibição do Gráfico (Usando Matplotlib)
    fig_mhs, ax = plt.subplots(figsize=(10, 5))
    ax.plot(t, y)
    ax.set_title(f'Gráfico de Posição x Tempo (f={frequencia} Hz, A={amplitude})')
    ax.set_xlabel('Tempo (s)')
    ax.set_ylabel('Posição (y)')
    ax.grid(True)
    st.pyplot(fig_mhs)

# -----------------------------------------------------------
# ABA 2: Queda Livre
# -----------------------------------------------------------
with aba_queda:
    st.header('Queda Livre (Cinemática)')
    st.write("Cálculo da Distância Percorrida ($\Delta h$) e Velocidade Final ($V_f$)")
    st.write("Equações: $$V_f = g \cdot t \quad \text{e} \quad \Delta h = \frac{1}{2} g \cdot t^2$$")

    # 1. Controles Locais da Aba
    col_g, col_t = st.columns(2)
    gravidade = col_g.number_input("Gravidade (m/s²)", value=9.81, step=0.01, key='g_queda')
    tempo_queda = col_t.slider("Tempo de Queda (s)", 0.5, 5.0, 2.0, step=0.1, key='t_queda')

    # 2. Cálculos
    velocidade_final = gravidade * tempo_queda
    distancia_percorrida = 0.5 * gravidade * (tempo_queda ** 2)

    # 3. Exibição dos Resultados (Texto)
    st.markdown(f"""
    ---
    **Resultados para $t = {tempo_queda}$ s:**
    * Velocidade Final ($V_f$): **{velocidade_final:.2f} m/s**
    * Distância Percorrida ($\Delta h$): **{distancia_percorrida:.2f} metros**
    ---
    """)
    
    # 4. Gráfico de Posição x Tempo (Usando st.line_chart)
    t_plot = np.linspace(0, tempo_queda, 100)
    d_plot = 0.5 * gravidade * (t_plot ** 2)
    df_queda = pd.DataFrame({'Tempo (s)': t_plot, 'Distância (m)': d_plot})
    st.subheader('Gráfico de Distância x Tempo')
    st.line_chart(df_queda, x='Tempo (s)', y='Distância (m)')

# -----------------------------------------------------------
# ABA 3: Lei de Ohm (NOVA IMPLEMENTAÇÃO)
# -----------------------------------------------------------
with aba_ohm:
    st.header('Lei de Ohm (Circuitos Elétricos)')
    st.write("A Tensão é diretamente proporcional à Corrente e à Resistência.")
    st.write("Equação: $$V = R \cdot I$$")

    # 1. Controles Locais da Aba
    col_r, col_i = st.columns(2)
    resistencia = col_r.number_input("Resistência (R em $\Omega$)", value=10.0, min_value=0.1, step=1.0, key='r_ohm')
    corrente = col_i.slider("Corrente (I em Amperes)", 0.1, 5.0, 1.0, step=0.1, key='i_ohm')

    # 2. Cálculos
    tensao = resistencia * corrente

    # 3. Exibição dos Resultados (Texto)
    st.markdown(f"""
    ---
    **Resultado da Tensão (V):**
    * Para $R = {resistencia:.1f} \Omega$ e $I = {corrente:.1f}$ A: **{tensao:.2f} Volts**
    ---
    """)
    
    # 4. Gráfico de Tensão x Corrente (Mantendo R constante)
    st.subheader('Gráfico de Tensão ($V$) x Corrente ($I$)')
    i_plot = np.linspace(0, 5.0, 50)
    v_plot = resistencia * i_plot
    df_ohm = pd.DataFrame({'Corrente (A)': i_plot, 'Tensão (V)': v_plot})
    
    fig_ohm, ax_ohm = plt.subplots(figsize=(10, 5))
    ax_ohm.plot(df_ohm['Corrente (A)'], df_ohm['Tensão (V)'], label=f'R = {resistencia} $\Omega$')
    ax_ohm.scatter(corrente, tensao, color='red', zorder=5, label='Ponto Atual')
    ax_ohm.set_title(f'Relação Linear entre V e I (Resistência Fixa)')
    ax_ohm.set_xlabel('Corrente (I em A)')
    ax_ohm.set_ylabel('Tensão (V em V)')
    ax_ohm.legend()
    ax_ohm.grid(True)
    st.pyplot(fig_ohm)

# -----------------------------------------------------------
# ABA 4: 2ª Lei de Newton (NOVA IMPLEMENTAÇÃO)
# -----------------------------------------------------------
with aba_newton:
    st.header('2ª Lei de Newton (Dinâmica)')
    st.write("A Força resultante é o produto da Massa pela Aceleração.")
    st.write("Equação: $$F = m \cdot a$$")

    # 1. Controles Locais da Aba
    col_m, col_a = st.columns(2)
    massa = col_m.number_input("Massa (m em kg)", value=5.0, min_value=0.1, step=0.5, key='m_newton')
    aceleracao = col_a.slider("Aceleração (a em $m/s^2$)", 0.5, 10.0, 2.0, step=0.1, key='a_newton')

    # 2. Cálculos
    forca = massa * aceleracao

    # 3. Exibição dos Resultados (Texto)
    st.markdown(f"""
    ---
    **Resultado da Força (F):**
    * Para $m = {massa:.1f}$ kg e $a = {aceleracao:.1f}$ m/s²: **{forca:.2f} Newtons (N)**
    ---
    """)
    
    # 4. Gráfico de Força x Aceleração (Mantendo m constante)
    st.subheader('Gráfico de Força ($F$) x Aceleração ($a$)')
    a_plot = np.linspace(0, 10.0, 50)
    f_plot = massa * a_plot
    df_newton = pd.DataFrame({'Aceleração (m/s²)': a_plot, 'Força (N)': f_plot})

    fig_newton, ax_newton = plt.subplots(figsize=(10, 5))
    ax_newton.plot(df_newton['Aceleração (m/s²)'], df_newton['Força (N)'], label=f'm = {massa} kg')
    ax_newton.scatter(aceleracao, forca, color='red', zorder=5, label='Ponto Atual')
    ax_newton.set_title(f'Relação Linear entre F e a (Massa Fixa)')
    ax_newton.set_xlabel('Aceleração (a em $m/s^2$)')
    ax_newton.set_ylabel('Força (F em N)')
    ax_newton.legend()
    ax_newton.grid(True)
    st.pyplot(fig_newton)

# -----------------------------------------------------------
# ABA 5: Dilatação Térmica (NOVA IMPLEMENTAÇÃO)
# -----------------------------------------------------------
with aba_dilatacao:
    st.header('Dilatação Térmica Linear')
    st.write("O aumento no comprimento é proporcional ao comprimento inicial, ao coeficiente de dilatação e à variação de temperatura.")
    st.write("Equações: $$\Delta L = \alpha \cdot L_0 \cdot \Delta T \quad \text{e} \quad L_f = L_0 + \Delta L$$")

    # 1. Controles Locais da Aba
    col_l0, col_dt = st.columns(2)
    comprimento_inicial = col_l0.number_input("Comprimento Inicial ($L_0$ em metros)", value=10.0, min_value=0.1, step=1.0, key='l0_dilat')
    delta_temperatura = col_dt.slider("Variação de Temperatura ($\Delta T$ em °C)", 5, 200, 50, step=5, key='dt_dilat')
    
    # Coeficiente (Valor típico de aço: 12 x 10^-6 °C^-1)
    # Usando number_input para notação científica
    coeficiente_dilatacao = st.number_input(
        "Coeficiente de Dilatação Linear ($\\alpha$ em $10^{-6}$ $\\text{°C}^{-1}$)", 
        value=12.0, min_value=0.1, step=1.0, format="%.1f", key='alpha_dilat'
    )
    alpha_real = coeficiente_dilatacao * 1e-6 # Convertendo para o valor real

    # 2. Cálculos
    variacao_comprimento = alpha_real * comprimento_inicial * delta_temperatura
    comprimento_final = comprimento_inicial + variacao_comprimento

    # 3. Exibição dos Resultados (Texto)
    st.markdown(f"""
    ---
    **Resultados da Dilatação:**
    * Variação do Comprimento ($\Delta L$): **{variacao_comprimento * 1000:.3f} mm** (ou ${variacao_comprimento:.2e}$ m)
    * Comprimento Final ($L_f$): **{comprimento_final:.5f} metros**
    ---
    """)
    
    # 4. Gráfico de Comprimento Final x Variação de Temperatura
    st.subheader('Gráfico de Comprimento Final ($L_f$) x Variação de Temperatura ($\Delta T$)')
    
    # Faixa de temperatura para o gráfico
    dt_plot = np.linspace(0, 200, 50)
    lf_plot = comprimento_inicial + (alpha_real * comprimento_inicial * dt_plot)
    df_dilatacao = pd.DataFrame({'Variação de Temperatura (°C)': dt_plot, 'Comprimento Final (m)': lf_plot})
    
    fig_dilatacao, ax_dilatacao = plt.subplots(figsize=(10, 5))
    ax_dilatacao.plot(df_dilatacao['Variação de Temperatura (°C)'], df_dilatacao['Comprimento Final (m)'], 
                      label=f'$L_0={comprimento_inicial}$ m, $\\alpha={coeficiente_dilatacao} \cdot 10^{{-6}}$')
    ax_dilatacao.scatter(delta_temperatura, comprimento_final, color='red', zorder=5, label='Ponto Atual')
    ax_dilatacao.set_title('Comprimento Final vs. Variação de Temperatura')
    ax_dilatacao.set_xlabel('Variação de Temperatura ($\Delta T$ em °C)')
    ax_dilatacao.set_ylabel('Comprimento Final ($L_f$ em m)')
    ax_dilatacao.ticklabel_format(useOffset=False) # Para evitar notação científica no eixo Y se os valores forem próximos
    ax_dilatacao.legend()
    ax_dilatacao.grid(True)
    st.pyplot(fig_dilatacao)

# --- Observação Final ---
st.sidebar.markdown('---')
st.sidebar.info('As abas 3, 4 e 5 foram preenchidas com as simulações solicitadas: Lei de Ohm, 2ª Lei de Newton e Dilatação Térmica.')
