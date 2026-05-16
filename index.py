import streamlit as st

st.title('Sistema de Chamados')


#Criar Lista de Chamados
if 'chamados' not in st.session_state:
    st.session_state.chamados = []

st.subheader('Abrir Chamado')
titulo=st.text_input('Título do Chamado')
descricao=st.text_area('Descrição do serviço')


if st.button('Abrir Chamado'):
    if titulo != '' and descricao != '':

        chamado = {
            'titulo': titulo,
            'descricao' : descricao,
            'status': 'aberto'
        }
        st.session_state.chamados.append(chamado)
        st.success('Chamado aberto com sucesso')

        