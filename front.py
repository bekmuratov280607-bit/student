import streamlit as st
import requests


api_url = "http://127.0.0.1:8000/predict"

st.title('Прогноз writing_score')

gender = st.selectbox('Пол ', ["male", "female"])
race= st.selectbox('Группа', ['gender A', 'gender B' ,'gender C', 'gender D' ,'gender E'])
parental = st.selectbox('Образование: ', ["bachelor's degree", "master's degree", "high school","some collage", "some high school"])
lunch = st.selectbox('Обет: ' , ["standard", "free/reduced" ])
test = st.selectbox('Тест: ', ["none", 'completed'])
math_score = st.number_input('Баллы по математика:' , value=0)
reading_score = st.number_input('Баллы по reading:' , value=0)


student_data = {
    "gender": gender,
    "race_ethnicity": race,
    "parental": parental,
    "lunch": lunch,
    "test": test,
    "math": math_score,
    "reading_score": reading_score
}

if st.button('Проверка'):

    try:
        answer = requests.post(api_url, json=student_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Результат: {result.get('Writing_score')}')
            #st.json(result)

        else:
            st.error(f'Ошибка:{answer.status_code}')

    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')