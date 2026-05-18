import React, { useEffect, useState } from "react";
import Sidebar from "../../components/Sidebar/Sidebar";
import { useLocation } from "react-router-dom";
import axios from "axios";
import API_BASE_URL from "../../config";

const Resume = () => {
  const location = useLocation();
  const { state } = location;

  const [vacancies, setVacancies] = useState([]);
  const initialVacancy = state?.selectedVacancy || "";

  const [selectedVacancy, setSelectedVacancy] = useState(initialVacancy);
  const [selectedFile, setSelectedFiles] = useState([]);
  const [criteria, setCriteria] = useState("");
  const [review, setReview] = useState(null);

  useEffect(() => {
    const fetchVacancies = async () => {
      const token = localStorage.getItem("access_token");

      // Используем Promise.allSettled для обработки результатов независимо
      const results = await Promise.allSettled([
        axios.get(`${API_BASE_URL}/vacancy/get_vacancies/`, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }),
        axios.get(`${API_BASE_URL}/vacancy/get_user_vacancies/`, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }),
      ]);

      // Объявляем allVacancies заранее
      let allVacancies = [];

      // Обрабатываем результаты каждого запроса
      results.forEach((result) => {
        if (result.status === "fulfilled" && result.value.status === 200) {
          allVacancies.push(...result.value.data.vacancies);
        } else {
          console.error("Ошибка при получении вакансий:", result.reason);
        }
      });

      // Устанавливаем объединенный список вакансий
      setVacancies(allVacancies);
    };

    fetchVacancies();
  }, []);

  const handleFileChange = (event) => {
    const files = Array.from(event.target.files);
    const pdfFiles = files.filter((file) => file.type === "application/pdf");
  
    if (pdfFiles.length === 0) {
      alert("Пожалуйста, выберите файлы только в формате PDF.");
      event.target.value = null; // Очищаем input
      return;
    }
  
    setSelectedFiles(pdfFiles); // Теперь здесь достаточно сохранить pdfFiles
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
  
    if (selectedFile.length === 0) { // Здесь нужно контролировать массив selectedFile, а не single selectedFile
      alert("Пожалуйста, выберите файл резюме.");
      return;
    }
  
    if (!criteria) {
      alert("Пожалуйста, заполните критерии оценивания.");
      return;
    }
  
    try {
      const formData = new FormData();
      selectedFile.forEach(file => {
        formData.append("files", file); // Правильное добавление каждого файла в FormData
      });
  
      const token = localStorage.getItem("access_token");
      
      // Первый запрос на загрузку файлов
      const uploadResponse = await axios.post(`${API_BASE_URL}/analyzer/upload`, formData, {
        headers: {
          "Content-Type": "multipart/form-data",
          "Authorization": `Bearer ${token}`,
        },
      });

      // Проверяем ответ на наличие file_ids
      if (uploadResponse.data.upload_status && uploadResponse.data.file_ids) {
        const file_ids = uploadResponse.data.file_ids;

        // Второй запрос на анализ файлов
        const processResponse = await axios.post(`${API_BASE_URL}/analyzer/process-files`, {
          file_ids: file_ids,
          user_prompt: criteria, // Здесь добавляем criteria
        }, {
          headers: {
            "Authorization": `Bearer ${token}`,
          },
        });

        // Обработка ответа с рецензией
        const reviews = processResponse.data;
        const reviewText = reviews.map(review => review.text).join("\n\n\n\n"); // Объединяем тексты

        // Устанавливаем рецензию в состояние
        setReview(reviewText);
      } else {
        alert("Не удалось загрузить файлы.");
      }
    } catch (error) {
      console.error("Ошибка отправки резюме:", error);
      alert("Ошибка при отправке резюме. Попробуйте снова.");
    }
  };

  return (
    <div style={styles.mainContainer}>
      <Sidebar />
      <div style={styles.contentContainer}>
        <div style={styles.container}>
          <h2 style={styles.title}>Анализ резюме</h2>
          <form style={styles.form} onSubmit={handleSubmit}>
            <label style={styles.label}>Вакансия</label>
            <select
              style={styles.input}
              value={selectedVacancy}
              onChange={(e) => setSelectedVacancy(e.target.value)}
            >
              <option value="">Выберите вакансию</option>
              {vacancies.map((vacancy) => (
                <option key={vacancy.id} value={vacancy.title}>
                  {vacancy.title}
                </option>
              ))}
            </select>

            <label style={styles.label}>Резюме (PDF)</label>
            <input
              type="file"
              accept="application/pdf"
              multiple
              style={styles.fileInput}
              onChange={handleFileChange}
            />

            <label style={styles.label}>Критерии оценивания резюме</label>
            <textarea
              style={styles.textarea}
              placeholder="Введите критерии"
              value={criteria}
              onChange={(e) => setCriteria(e.target.value)}
            ></textarea>

            <button type="submit" style={styles.button}>
              Отправить
            </button>
          </form>

          <div style={styles.example}>
            <h3 style={styles.subtitle}>Пример заполнения</h3>
            <form style={styles.form}>
              <label style={styles.label}>Вакансия</label>
              <select style={styles.input} name="vacancy" disabled>
                <option value="Продавец">Продавец</option>
              </select>

              <label style={styles.label}>Резюме (PDF)</label>
              <input
                type="text"
                value="resume_example.pdf"
                style={styles.fileInput}
                disabled
              />

<label style={styles.label}>Критерии оценивания резюме</label>
<textarea
  style={styles.textarea_example}
  value={
    "Критерии для вакансии \"Охранник\":\n\n" +
    "1. Опыт работы, максимум 20 баллов\n" +
    "  - более 5 лет - 20 баллов\n" +
    "  - от 3 до 4 лет - 15 баллов\n" +
    "  - от 1 до 2 лет - 10 баллов\n" +
    "  - нет опыта - 5 баллов\n\n" +
    "2. Наличие судимостей, максимум 20 баллов\n" +
    "  - Нет судимостей - 20 баллов\n" +
    "  - Судимости по легким статьям - 10 баллов\n" +
    "  - Судимости по тяжелым статьям - 0 баллов\n\n" +
    "3. Возраст, максимум 10 баллов\n" +
    "  - от 25 до 55 лет - 10 баллов\n" +
    "  - от 55 лет - 10 баллов\n" +
    "  - до 25 лет - 5 баллов\n" +
    "  - до 18 лет - 0 баллов\n\n" +
    "4. Пол, максимум 10 баллов\n" +
    "  - мужской - 10 баллов\n" +
    "  - женский - 0 баллов\n\n" +
    "5. Готовность работы в ночную смену, максимум 20 баллов\n" +
    "  - готов - 20 баллов\n" +
    "  - не готов - 0 баллов\n\n" +
    "6. Локация, максимум 20 баллов\n" +
    "  - Москва - 20 баллов\n" +
    "  - Московская область - 15 баллов\n" +
    "  - Не из МО и Москвы, готов к вахте - 10 баллов\n" +
    "  - Не из МО и Москвы, не готов к вахте - 0 баллов"
  }
  disabled/>

            </form>
          </div>
        </div>

        <div style={styles.reviewContainer}>
          <h2 style={styles.title}>Рецензия</h2>
          {review ? (
            <div style={styles.reviewContent}>
              <p>{review}</p>
            </div>
          ) : (
            <p style={styles.placeholder}>
              Здесь будет отображена рецензия после анализа резюме.
            </p>
          )}
        </div>
      </div>
    </div>
  );
};

const styles = {
  mainContainer: {
    display: "flex",
    flexDirection: "row",
    fontFamily: "ManropeRegular",
  },
  contentContainer: {
    display: "flex",
    flexDirection: "row",
    width: "100%",
  },
  container: {
    flex: 2,
    paddingTop: "30px",
    paddingLeft: "40px",
  },
  reviewContainer: {
    flex: 1,
    padding: "30px",
    borderLeft: "1px solid #ccc",
    backgroundColor: "#f9f9f9",
  },
  reviewContent: {
    fontSize: "16px",
    lineHeight: "1.5",
    color: "#333",
  },
  placeholder: {
    fontFamily: "ManropeRegular",
    fontSize: "16px",
    fontStyle: "italic",
    color: "#999",
  },
  title: {
    fontFamily: "ManropeMedium",
    fontSize: "24px",
    marginBottom: "20px",
  },
  form: {
    display: "flex",
    flexDirection: "column",
    gap: "30px",
  },
  label: {
    fontFamily: "ManropeMedium",
    fontSize: "20px",
    fontWeight: "bold",
  },
  input: {
    fontFamily: "ManropeRegular",
    padding: "10px",
    fontSize: "16px",
    border: "1px solid #ccc",
    borderRadius: "5px",
  },
  textarea: {
    padding: "10px",
    fontFamily: "ManropeRegular",
    fontSize: "16px",
    border: "1px solid #ccc",
    borderRadius: "5px",
    resize: "none",
    height: "100px",
  },
  textarea_example: {
    padding: "10px",
    fontFamily: "ManropeRegular",
    fontSize: "16px",
    border: "1px solid #ccc",
    borderRadius: "5px",
    resize: "none",
    height: "300px",
  },
  fileInput: {
    padding: "10px",
    fontFamily: "ManropeRegular",
    fontSize: "16px",
    border: "1px solid #ccc",
    borderRadius: "5px",
    cursor: "pointer",
  },
  button: {
    fontFamily: "ManropeRegular",
    padding: "15px 60px",
    fontSize: "14px",
    backgroundColor: "#004FFF",
    color: "#FFF",
    border: "none",
    borderRadius: "5px",
    cursor: "pointer",
  },
  example: {
    marginTop: "40px",
  },
  subtitle: {
    fontSize: "20px",
    marginBottom: "10px",
  },
};

export default Resume;
